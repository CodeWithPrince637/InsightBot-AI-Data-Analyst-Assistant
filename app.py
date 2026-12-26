import os
import streamlit as st
import pandas as pd
from dotenv import load_dotenv
from pypdf import PdfReader
from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

st.set_page_config(page_title="InsightBot", page_icon="🤖")

st.title("InsightBot - AI Data Analyst Assistant")
st.write("Upload a PDF or CSV file and ask questions in simple language.")

uploaded_file = st.file_uploader("Upload your file", type=["pdf", "csv"])

vector_store = None

if uploaded_file is not None and uploaded_file.name.endswith(".csv"):
    df = pd.read_csv(uploaded_file)
    st.success(f"File uploaded: {uploaded_file.name}")
    st.write("Rows:", df.shape[0], "Columns:", df.shape[1])
    st.dataframe(df.head())

elif uploaded_file is not None and uploaded_file.name.endswith(".pdf"):
    reader = PdfReader(uploaded_file)
    documents = []
    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text()
        if page_text:
            documents.append({"text": page_text, "page": page_number})

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = []
    for doc in documents:
        pieces = splitter.split_text(doc["text"])
        for piece in pieces:
            chunks.append({"text": piece, "page": doc["page"]})

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    chunk_texts = []
    for chunk in chunks:
        chunk_texts.append(chunk["text"])

    embeddings = embedding_model.embed_documents(chunk_texts)

    metadatas = []
    for chunk in chunks:
        metadatas.append({"page": chunk["page"]})

    text_embeddings = list(zip(chunk_texts, embeddings))

    vector_store = FAISS.from_embeddings(
        text_embeddings=text_embeddings,
        embedding=embedding_model,
        metadatas=metadatas
    )

    st.success("PDF is ready. Ask your question below.")

question = st.text_input("Ask your question:")

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

if question:
    if vector_store is not None:
        results = vector_store.similarity_search(question, k=3)

        context = ""
        for result in results:
            context += f"\nPage {result.metadata['page']}: {result.page_content}\n"

        prompt = f"""
        Answer the question only from the text given below.
        If the answer is not in the text, say: Answer not found in document.
        Also tell the page number from where you took the answer.

        Text:
        {context}

        Question: {question}
        """

        answer = llm.invoke(prompt)
        st.write(answer.content)
    else:
        answer = llm.invoke(question)
        st.write(answer.content)