import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    # =========================
    # APP
    # =========================
    APP_NAME = "ORION"
    APP_VERSION = "3.0"

    # =========================
    # OPENROUTER
    # =========================
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

    MODEL = os.getenv(
        "MODEL",
        "openai/gpt-oss-20b:free"
    )

    # =========================
    # TELEGRAM
    # =========================
    TELEGRAM_BOT_TOKEN = os.getenv(
        "TELEGRAM_BOT_TOKEN"
    )

    # =========================
    # EMBEDDING
    # =========================
    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )

    # =========================
    # RAG
    # =========================
    TOP_K = int(
        os.getenv("TOP_K", 5)
    )

    MAX_CONTEXT_DOCUMENTS = int(
        os.getenv("MAX_CONTEXT_DOCUMENTS", 5)
    )

    # =========================
    # AI
    # =========================
    TEMPERATURE = float(
        os.getenv("TEMPERATURE", 0.3)
    )


settings = Settings()