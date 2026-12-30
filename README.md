# AI Chatbot

A conversational assistant built with Streamlit and the Groq API. It uses the
`openai/gpt-oss-120b` model to answer questions, explain complex topics, help
with writing, and assist with code.

## Features

- Chat interface with suggested prompts for getting started
- Conversation context maintained during the current Streamlit session
- Sidebar control to start a fresh chat
- Light and dark themes
- Groq API integration

Conversations are held in Streamlit session state and are not saved to a
persistent database.

## Requirements

- Python
- A Groq API key

## Setup

Create and activate a virtual environment, then install the dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project root and add your API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep this key private. The `.env` file is excluded from Git.

## Run

```bash
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Create an app from the `Apurv965/AI-ChatBot` repository.
2. Choose the `main` branch and `app.py` as the main file.
3. In **Advanced settings**, add this secret:

   ```toml
   GROQ_API_KEY = "your_groq_api_key"
   ```

   Keep the key in Streamlit Cloud's Secrets settings; do not commit it to Git.

## Project files

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit chat interface and Groq API calls |
| `requirements.txt` | Python dependencies |
| `.streamlit/config.toml` | Light and dark theme settings |
| `.gitignore` | Excludes secrets, environments, and hidden local files |
