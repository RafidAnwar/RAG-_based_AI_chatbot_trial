
# 🤖 AI Portfolio Assistant — Rafid Anwar

An interactive AI-powered portfolio assistant designed to help visitors,
recruiters, and potential collaborators explore my personal & professional background,
academic qualifications, technical skills, research experience, and projects
through natural conversations.

The chatbot uses Retrieval-Augmented Generation (RAG) to retrieve relevant
information from a personalized knowledge base and generate context-aware
responses with supporting source citations.


## 🚀 Live Demo

The chatbot is deployed on Streamlit Community Cloud and is publicly
accessible. No installation or API key is required to try it out.

Explore my professional background, technical skills, research experience,
and projects through an interactive AI-powered conversation.

👉 **[Click here to try my AI Portfolio Assistant](https://rafid-portfolio-bot.streamlit.app)**

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://rafid-portfolio-bot.streamlit.app)

## ✨ Features

- **Interactive Q&A:** Ask questions about my education, skills, projects,
  research experience, and career interests.
- **Document-Based Retrieval:** Retrieve relevant information from a
  personalized knowledge base using semantic search.
- **Context-Aware Conversations:** Maintain conversation history to understand
  follow-up questions.
- **Source Citations:** Provide transparent and verifiable answers with
  expandable source references.
- **Updatable Knowledge Base:** Easily add or modify portfolio information
  through PDF, Markdown, and plain text files.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Google Gemini | LLM-powered response generation |
| ChromaDB | Vector database and semantic retrieval |
| Streamlit | Interactive chatbot interface | RAG | 

## 🧠 How It Works

1. Portfolio documents are loaded from the `data/` directory.
2. Documents are processed, divided into chunks, and converted into embeddings.
3. Embeddings are stored in the ChromaDB vector database.
4. Relevant document passages are retrieved based on the user's question.
5. The LLM generates a context-aware response using the retrieved information.
6. The answer is displayed with supporting source citations.

## 🚀 Quick Start

### 1. Install dependencies

Python 3.10 or newer is required.

```bash
python -m pip install -r requirements.txt
```

### 2. Configure the API key

Obtain a Google Gemini API key from
[Google AI Studio](https://aistudio.google.com/apikey).

Set the environment variable:

**Windows (PowerShell)**

```bash
$env:GOOGLE_API_KEY="your_api_key"
```

**Linux / macOS**

```bash
export GOOGLE_API_KEY="your_api_key"
```

### 3. Build the database and launch the application

```bash
python ingest.py
python -m streamlit run app.py
```

The chatbot will open automatically in your browser.

## 📂 Project Structure

```text
chatbot/
├── data/                 # Personal portfolio knowledge base
├── app.py                # Streamlit chatbot interface
├── chatbot.py            # RAG agent and response generation
├── ingest.py             # Document processing and vector indexing
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

## 🔄 Updating the Knowledge Base

To update the chatbot with new information:

1. Add or modify PDF, Markdown (`.md`), or text (`.txt`) files
   in the `data/` directory.
2. Rebuild the vector database:

   ```bash
   python ingest.py
   ```

3. Restart the Streamlit application.

No changes to the chatbot's core logic are required.

## 🌐 Portfolio

Visit my personal portfolio to learn more about my work, technical
background, and professional interests.

[rafidanwar.github.io](https://rafidanwar.github.io/)

## 📚 Acknowledgements

This project was developed by adapting and extending a chatbot starter
project from a LinkedIn Learning course into a personalized,
RAG-powered AI portfolio assistant.
