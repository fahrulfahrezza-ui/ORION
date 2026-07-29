from app.rag.rag_engine import build_rag
from app.providers.openrouter import ask_chat


def ask_rag(question: str):

    prompt = build_rag(question)

    return ask_chat(prompt)