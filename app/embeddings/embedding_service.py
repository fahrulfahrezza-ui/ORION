from app.embeddings.model import get_model


def create_embedding(text: str) -> list[float]:
    """
    Mengubah text menjadi embedding vector.
    """

    model = get_model()

    vector = model.encode(
        text,
        convert_to_numpy=True
    )

    return vector.tolist()