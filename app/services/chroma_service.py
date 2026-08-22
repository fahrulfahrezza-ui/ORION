import chromadb

client = chromadb.PersistentClient(path="storage/chroma")

collection = client.get_or_create_collection(
    name="knowledge"
)


class ChromaService:

    @staticmethod
    def add(
        id: str,
        embedding,
        document: str,
        metadata: dict,
    ):
        collection.add(
            ids=[id],
            embeddings=[embedding],
            documents=[document],
            metadatas=[metadata],
        )

    @staticmethod
    def search(
        embedding,
        top_k=5,
    ):
        return collection.query(
            query_embeddings=[embedding],
            n_results=top_k,
        )

    @staticmethod
    def delete(
        id: str,
    ):
        collection.delete(
            ids=[id]
        )