from app.vectorstore.chroma_client import collection
from app.embeddings.embedding_service import create_embedding


def add_document(
    document_id: str,
    text: str,
    metadata: dict | None = None,
):
    embedding = create_embedding(text)

    collection.upsert(
        ids=[document_id],
        documents=[text],
        embeddings=[embedding],
        metadatas=[metadata or {}],
    )


def get_document(document_id: str):
    result = collection.get(
        ids=[document_id]
    )

    return result