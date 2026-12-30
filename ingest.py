import os
import shutil
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

DOCS_DIR = "docs"

CHROMA_DIR = "chroma_db"


def load_documents():
    documents = []
    for name in sorted(os.listdir(DOCS_DIR)):
        if not name.endswith(".md"):
            continue
        path = os.path.join(DOCS_DIR, name)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        documents.append({"source": name, "text": text})
    return documents

def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    texts = [d["text"] for d in documents]
    metadatas = [{"source": d["source"]} for d in documents]
    return splitter.create_documents(texts, metadatas=metadatas)    


def build_vector_store(chunks):
    if os.path.exists(CHROMA_DIR):
        shutil.rmtree(CHROMA_DIR)
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    return Chroma.from_documents(chunks, embeddings, persist_directory=CHROMA_DIR)

if __name__ == "__main__":
    docs = load_documents()
    chunks = split_documents(docs)
    print("Loaded", len(docs), "files ->", len(chunks), "chunks")
    store = build_vector_store(chunks)
    print("Stored", len(chunks), "chunks in", CHROMA_DIR)
