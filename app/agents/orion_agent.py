from app.providers.openrouter import ask_agent
from app.ai.parser import parse_ai


class OrionAgent:

    @staticmethod
    def think(message: str):

        response = ask_agent(message)

        return parse_ai(response)