# NayePankh AI Volunteer Assistant

An AI-powered chatbot built for NayePankh Foundation using Retrieval-Augmented Generation (RAG).

## Features

* Website-aware chatbot
* Semantic search using FAISS
* HuggingFace embeddings
* Gemini-powered responses
* Conversational memory
* Source attribution
* Streamlit chat interface

## Tech Stack

* Python
* Streamlit
* Gemini API
* FAISS
* HuggingFace Embeddings
* LangChain
* BeautifulSoup

## How It Works

1. Scrapes content from the NayePankh website
2. Splits content into chunks
3. Creates vector embeddings
4. Stores embeddings in FAISS
5. Retrieves relevant information for user queries
6. Uses Gemini to generate contextual responses

## Run Locally

```bash
pip install -r requirements.txt
python scraper.py
python vectorstore.py
python -m streamlit run app.py
```

## Project Structure

```
├── app.py
├── scraper.py
├── vectorstore.py
├── requirements.txt
├── README.md
├── data/
└── faiss_index/
```
