from app.rag.context_builder import build_context
from app.prompts.rag_prompt import build_rag_prompt


def build_rag(question: str) -> str:
    """
    Membangun prompt lengkap untuk RAG.
    """

    context = build_context(question)

    prompt = build_rag_prompt(
        question=question,
        context=context
    )

    return prompt