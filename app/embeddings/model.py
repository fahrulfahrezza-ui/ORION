from sentence_transformers import SentenceTransformer
from app.core.config import settings

_model = SentenceTransformer(
    settings.EMBEDDING_MODEL
)


def get_model():
    return _model