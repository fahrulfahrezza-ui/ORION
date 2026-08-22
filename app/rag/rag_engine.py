from app.rag.context_builder import build_context
from app.prompts.rag_prompt import build_rag_prompt
from app.providers.openrouter import ask_chat


def ask(
    question: str,
    user_id: int
) -> str:
    """
    Pipeline lengkap RAG dengan isolasi knowledge berdasarkan user.
    """

    context = build_context(
        question=question,
        user_id=user_id
    )

    if not context.strip():
        return "Knowledge tidak ditemukan."

    prompt = build_rag_prompt(
        question=question,
        context=context,
    )

    messages = [
        {
            "role": "user",
            "content": prompt,
        }
    ]

    return ask_chat(messages)