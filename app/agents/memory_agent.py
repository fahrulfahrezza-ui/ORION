from app.providers.openrouter import ask_memory
from app.ai.parser import parse_ai


class MemoryAgent:

    @staticmethod
    def think(message: str):

        response = ask_memory(message)

        return parse_ai(response)