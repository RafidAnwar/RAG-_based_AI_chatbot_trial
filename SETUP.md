# ☕ Build Your Own AI Chatbot — Course Starter

This is the starter project for the LinkedIn Learning course. The sample data is the handbook, product FAQ, 
store policies, an about page, and a catering guide for *Roya's Imaginary Cafe*, a fictional café in Cambridge, MA. 

## Quick Start (3 steps)

**1. Install**
```bash
python -m pip install -r requirements.txt
```

**2. Add your API key** (
Get a key at https://aistudio.gAQ.Ab8RN6IRCdgGQHyAzf6H-bZJN4AqQqS1AHOOR8fbz2pr010qcgoogle.com/apikey, then:

```bash
# Windows (PowerShell)
$env:GOOGLE_API_KEY="AIza..."
```

**3. Build the database, then run the app**
```bash
python ingest.py
python -m streamlit run app.py
```

Your browser opens to a working chatbot.
