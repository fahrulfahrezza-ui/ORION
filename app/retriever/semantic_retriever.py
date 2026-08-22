from app.services.vector_service import VectorService


def search(
    question: str,
    user_id: int,
    top_k: int = 5,
):
    """
    Semantic Search menggunakan vectorstore Knowledge ORION.

    Retriever menggunakan VectorService yang sama
    dengan pipeline ADD_KNOWLEDGE agar data yang
    disimpan dan data yang dicari berada pada
    collection Chroma yang sama.

    Search dibatasi berdasarkan user_id agar
    knowledge antar user tidak tercampur.
    """

    return VectorService.search(
        query=question,
        user_id=user_id,
        n_results=top_k,
    )