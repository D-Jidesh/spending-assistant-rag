import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from search import search

load_dotenv()

PROMPT = """You are a helpful assistant for Nova Bank customers.
Answer the question using ONLY the context below.
If the context does not contain the answer, reply exactly: I could not find that in the documents.
Keep the answer short.

Context:
{context}

Question: {question}
"""

def _text(content):
    if isinstance(content, list):
        return "".join(b.get("text", "") for b in content if isinstance(b, dict))
    return content

def answer(question):
    chunks = search(question, k=4)
    context = "\n\n".join(c.page_content for c in chunks)
    llm = ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite"),
        temperature=0,
        timeout=30,
        max_retries=1,
    )
    reply = llm.invoke(PROMPT.format(context=context, question=question))
    sources = sorted({c.metadata["source"] for c in chunks})
    return _text(reply.content), sources

if __name__ == "__main__":
    while True:
        question = input("Question: ")
        if question.lower() in ("quit", "exit"):
            break
        text, sources = answer(question)
        print("\nAnswer:", text)
	if "could not find" not in text.lower():
            print("Sources:", ", ".join(sources))