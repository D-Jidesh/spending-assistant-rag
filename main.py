import os
import sys

from dotenv import load_dotenv

load_dotenv()

from agent import build_agent


def main():
    provider = os.getenv("LLM_PROVIDER", "gemini")
    key_name = "OPENAI_API_KEY" if provider == "openai" else "GOOGLE_API_KEY"
    if not os.getenv(key_name):
        sys.exit(f"{key_name} is missing. Fill it in your .env file.")

    agent = build_agent()
    history = []

    print("Spending Assistant ready. Type 'exit' to quit.")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        if not question:
            continue

        history.append(("user", question))
        result = agent.invoke({"messages": history})
        history = result["messages"]
        print("\nAssistant:", _text(history[-1].content))


def _text(content):
    if isinstance(content, str):
        return content
    return "".join(p.get("text", "") for p in content if isinstance(p, dict))


if __name__ == "__main__":
    main()