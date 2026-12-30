from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

CHROMA_DIR = "chroma_db"

def search(question, k=3):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    store = Chroma(persist_directory=CHROMA_DIR, embedding_function=embeddings)
    return store.similarity_search(question, k=k)

if __name__ == "__main__":
    question = input("Question: ")
    results = search(question)
    for i, doc in enumerate(results, start=1):
        print("\n--- Result", i, "from", doc.metadata["source"], "---")
        print(doc.page_content)