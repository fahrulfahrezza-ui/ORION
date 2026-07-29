import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME = "ORION"
    APP_VERSION = "3.0"

    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

    MODEL = os.getenv(
        "MODEL",
        "openai/gpt-oss-20b:free"
    )


settings = Settings()