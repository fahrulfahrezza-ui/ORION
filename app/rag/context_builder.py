from app.retriever.semantic_retriever import search


def build_context(
    question: str,
    user_id: int,
    top_k: int = 5
) -> str:
    """
    Mengambil dokumen paling relevan
    berdasarkan user_id lalu menggabungkannya
    menjadi context.
    """

    results = search(
        question=question,
        user_id=user_id,
        top_k=top_k
    )

    documents = results.get("documents", [])

    if not documents:
        return ""

    docs = documents[0]

    context = "\n\n".join(docs)

    return context