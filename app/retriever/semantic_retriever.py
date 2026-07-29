from app.embeddings.embedding_service import create_embedding
from app.vectorstore.chroma_client import collection


def search(
    question: str,
    top_k: int = 5,
):
    """
    Semantic Search menggunakan embedding.
    """

    query_embedding = create_embedding(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
    )

    return results