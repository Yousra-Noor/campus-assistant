# 🎓 University Help Desk (RAG Chatbot)

A Streamlit chatbot that answers student questions using only university policy documents.

## Features
- Covers attendance, fees, exams, library and hostel policies
- Shows the source file under each answer
- Says when the answer is not in the documents
- Users can only ask questions

## Tech Stack
Streamlit, FAISS, Sentence Transformers (all-MiniLM-L6-v2) and Groq

## Project Structure
```
app.py             Chat interface
rag.py             Searches the FAISS index
llm.py             Calls the Groq API
config.py          Settings
requirements.txt   Dependencies
vector_store/      index.faiss and chunks.json
```

## Run Locally (Windows)
1. `pip install -r requirements.txt`
2. Create `.streamlit\secrets.toml` containing `GROQ_API_KEY = "your-key"`
3. `streamlit run app.py`

## Deploy on Streamlit Community Cloud
1. Upload the project to GitHub.
2. Create a new app, choose the repository and `app.py`.
3. Add `GROQ_API_KEY = "your-key"` under Secrets.
4. Deploy.
