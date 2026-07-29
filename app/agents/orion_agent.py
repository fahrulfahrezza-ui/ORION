from app.providers.openrouter import ask_ai
from app.ai.parser import parse_ai


class OrionAgent:

    @staticmethod
    def think(message: str):

        response = ask_ai(message)

        return parse_ai(response)