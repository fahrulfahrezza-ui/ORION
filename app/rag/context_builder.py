from app.retriever.semantic_retriever import search


def build_context(
    question: str,
    top_k: int = 5
) -> str:
    """
    Mengambil dokumen paling relevan
    lalu menggabungkannya menjadi context.
    """

    results = search(question, top_k)

    documents = results.get("documents", [])

    if not documents:
        return ""

    docs = documents[0]

    context = "\n\n".join(docs)

    return context