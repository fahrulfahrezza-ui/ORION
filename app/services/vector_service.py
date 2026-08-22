import chromadb

from app.services.embedding_service import EmbeddingService


class VectorService:

    client = chromadb.PersistentClient(
        path="storage/chroma"
    )

    collection = client.get_or_create_collection(
        name="knowledge"
    )

    @staticmethod
    def add(
        knowledge_id: int,
        title: str,
        content: str,
        user_id: int,
    ):
        embedding = EmbeddingService.embed(content)

        VectorService.collection.add(
            ids=[str(knowledge_id)],
            embeddings=[embedding],
            documents=[content],
            metadatas=[
                {
                    "title": title,
                    "user_id": user_id,
                }
            ],
        )

    @staticmethod
    def search(
        query: str,
        user_id: int,
        n_results: int = 5,
    ):
        embedding = EmbeddingService.embed(query)

        return VectorService.collection.query(
            query_embeddings=[embedding],
            n_results=n_results,
            where={
                "user_id": user_id
            },
        )

    @staticmethod
    def clear_knowledge(
        knowledge_id: int,
    ):
        prefix = f"{knowledge_id}_"

        result = VectorService.collection.get()

        ids = result.get("ids", [])

        matching_ids = [
            vector_id
            for vector_id in ids
            if str(vector_id).startswith(prefix)
        ]

        if matching_ids:
            VectorService.collection.delete(
                ids=matching_ids
            )

    @staticmethod
    def delete(
        knowledge_id: int,
    ):
        prefix = f"{knowledge_id}_"

        result = VectorService.collection.get()

        ids = result.get("ids", [])

        matching_ids = [
            vector_id
            for vector_id in ids
            if str(vector_id).startswith(prefix)
        ]

        if matching_ids:
            VectorService.collection.delete(
                ids=matching_ids
            )