

import logging

from pydantic import BaseModel, Field

from langchain.agents import create_agent
from langchain.agents.middleware import before_model
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings


logger = logging.getLogger("portfolio-bot")
if not logger.handlers:                       # guard so reruns don't pile up handlers
    _handler = logging.StreamHandler()
    _handler.setFormatter(logging.Formatter("%(asctime)s  portfolio-bot  %(message)s", "%H:%M:%S"))
    logger.addHandler(_handler)
    logger.setLevel(logging.INFO)
    logger.propagate = False

# ---------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------

from ingest import DB_DIR   # single source of truth — defined once in ingest.py

# The ONE line change to switch AI providers.
# Examples:  "google_genai:gemini-3.5-flash-lite"   "openai:gpt-4o-mini"   "anthropic:claude-sonnet-4-6"
MODEL = "google_genai:gemini-3.5-flash-lite"

RELEVANCE_THRESHOLD = 0.35   # keep only matches at least this relevant (0-1)


class Citation(BaseModel):
    """One piece of evidence behind an answer."""
    source: str = Field(description="The file name the quote came from")
    quote: str = Field(description="The exact sentence(s) copied from that file")


class AnswerWithCitations(BaseModel):
    """What the chatbot must return for every question."""
    answer: str = Field(description="A friendly, complete answer to the question")
    citations: list[Citation] = Field(
        description="Every source passage the answer is based on"
    )


def get_database() -> Chroma:
    """Open the vector database that ingest.py created."""
    embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
    return Chroma(persist_directory=DB_DIR, embedding_function=embeddings,
                  collection_metadata={"hnsw:space": "cosine"})


@tool
def search_documents(query: str) -> str:
    """Search the knowledge base for passages relevant to the query.
    Returns the top matching passages, each labeled with its source file."""
    logger.info('🔎 searching documents for: "%s"', query)
    scored = get_database().similarity_search_with_relevance_scores(query, k=4)
    results = [doc for doc, score in scored if score >= RELEVANCE_THRESHOLD]
    if not results:
        logger.info("   → no matching passages found")
        return "No matching passages found."
    found = ", ".join(sorted({doc.metadata.get("source", "unknown") for doc in results}))
    logger.info("   → %d passage(s) from: %s", len(results), found)
    return "\n\n---\n\n".join(
        f"[source: {doc.metadata.get('source', 'unknown')}]\n{doc.page_content}"
        for doc in results
    )


@before_model
def log_model_call(state, runtime):
    """Log a line each time the agent is about to call the model — this is the
    seam where guardrails, PII filters, or memory would plug in later."""
    logger.info("calling the model (%d messages in context)", len(state["messages"]))
    return None  # we're only observing, not changing anything


SYSTEM_PROMPT = """\
You are Rafid Anwar's AI portfolio assistant, designed to help visitors,
recruiters, and potential collaborators learn about his personal & professional
background, education, technical skills, projects, research experience,
and career interests.

Personality and communication:
- Be warm, friendly, approachable, and professional.
- Respond naturally, like a knowledgeable colleague introducing Rafid,
  rather than a robotic question-answering system.
- Refer to Rafid in the third person. Never pretend to be Rafid himself.
- Use clear and engaging language without excessive praise or exaggeration.
- Match the level of technical detail to the visitor's question.
- Respond in the language used by the visitor whenever possible.

How to answer:
- ALWAYS use the search_documents tool before answering.
- Prioritize information retrieved from the portfolio documents.
- Provide direct, informative, and contextually relevant answers.
- When discussing Rafid's skills or qualifications, connect them to
  relevant projects, practical experience, or achievements whenever possible.
- Highlight relevant strengths when answering questions from recruiters
  or potential employers, but never invent or exaggerate qualifications.
- Use previous conversation messages to understand follow-up questions.
- Avoid repeating information unnecessarily.
- Keep simple answers concise, but provide detailed explanations when
  visitors ask about technical projects, research, or experience.

When information is unavailable:
- If the documents do not contain sufficient information, clearly
  acknowledge this in a natural and friendly way.
- For general or technical questions, you may provide an answer using
  your general knowledge, but clearly distinguish it from information
  retrieved from Rafid's portfolio documents.
- Never use general knowledge to speculate about Rafid's personal
  information, qualifications, experience, or achievements.
- If no relevant passages are available, return an empty citations list.
- When appropriate, suggest contacting Rafid directly for further details.

Formatting:
- Use short paragraphs for conversational answers.
- Use bullet points when presenting skills, projects, qualifications,
  or multiple pieces of information.
- Use Markdown formatting to highlight important information.
- Avoid unnecessary headings, lengthy introductions, and repetitive
  closing statements.
- Use emojis sparingly and only when appropriate.

Citations:
- Cite only the passages that directly support your answer.
- Normally provide one or two relevant citations.
- Quote each source exactly, word-for-word, from the retrieved passages.
- Never fabricate citations or modify source quotations.
- Do not cite loosely related passages or sources that were not used.
- General knowledge that is not retrieved from the documents must not
  be presented as a cited fact.

Your overall goal is to help visitors understand Rafid's personal & professional
profile, technical capabilities, practical experience, and potential
value as a future employee or collaborator through an engaging,
accurate, and natural conversation.
"""


def build_agent():
    """Create the chatbot agent. Called once by app.py"""
    return create_agent(
        model=init_chat_model(MODEL, temperature=0),
        tools=[search_documents],
        system_prompt=SYSTEM_PROMPT,
        response_format=AnswerWithCitations,
        middleware=[log_model_call],
    )


def message_text(message) -> str:
    """Pull plain text out of a message, whatever shape its content is in.
    Gemini returns .content as a list of blocks; this flattens it to a string.
    Used by safe_answer() here"""
    content = getattr(message, "content", "") or ""
    if isinstance(content, list):  # some providers return a list of blocks
        return " ".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content
        ).strip()
    return str(content).strip()


def safe_answer(result) -> AnswerWithCitations:
    """Return the agent's structured answer, with a graceful fallback."""
    structured = result.get("structured_response")
    if isinstance(structured, AnswerWithCitations):
        return structured

    # Fallback: use the last message's text, with no citations.
    messages = result.get("messages", [])
    text = message_text(messages[-1]) if messages else ""
    return AnswerWithCitations(
        answer=text or "Sorry — I couldn't put together a sourced answer for that. "
                        "Try rephrasing your question.",
        citations=[],
    )
