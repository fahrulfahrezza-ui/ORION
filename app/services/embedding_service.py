from sentence_transformers import SentenceTransformer


class EmbeddingService:

    model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    @staticmethod
    def embed(
        text: str,
    ):

        vector = EmbeddingService.model.encode(
            text
        )

        return vector.tolist()