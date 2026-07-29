from sentence_transformers import SentenceTransformer

# Model akan di-load sekali saja saat aplikasi berjalan
_model = SentenceTransformer("all-MiniLM-L6-v2")


def get_model():
    return _model