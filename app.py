from dotenv import load_dotenv
import os

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

import streamlit as st
import google.generativeai as genai

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# Configure Gemini
genai.configure(api_key=GOOGLE_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

# Load embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS database
db = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

# Session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Title
st.title("🤖 NayePankh AI Volunteer Assistant")

# Sidebar
st.sidebar.header("Suggested Questions")

selected_question = None

if st.sidebar.button("What is NayePankh Foundation?"):
    selected_question = "What is NayePankh Foundation?"

if st.sidebar.button("How can I donate?"):
    selected_question = "How can I donate?"

if st.sidebar.button("What impact do donations have?"):
    selected_question = "What impact do donations have?"

if st.sidebar.button("How can I contact NayePankh?"):
    selected_question = "How can I contact NayePankh?"

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input(
    "Ask a question about NayePankh Foundation"
)

# If a sidebar button was clicked, use that question
if selected_question:
    user_input = selected_question

if user_input:

    # Store user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Retrieve relevant chunks
    docs = db.similarity_search(
        user_input,
        k=3
    )

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    # Conversation history
    history = "\n".join(
        [
            f"{msg['role']}: {msg['content']}"
            for msg in st.session_state.messages[-6:]
        ]
    )

    prompt = f"""
You are a helpful AI assistant for NayePankh Foundation.

Your job is to answer questions based ONLY on the provided context.

Rules:
1. Use only the information present in the context.
2. Answer clearly and professionally.
3. Summarize long passages when necessary.
4. If the answer is not available in the context, respond:
'I could not find that information on the NayePankh website.'

Conversation History:
{history}

Context:
{context}

Question:
{user_input}
"""

    response = model.generate_content(prompt)

    answer = response.text

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(answer)

    # Store assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # Show sources
    with st.expander("Sources Used"):
        for i, doc in enumerate(docs):
            st.markdown(f"**Source {i+1}**")
            st.write(doc.page_content[:300] + "...")