from app.providers.openrouter import ask_memory
from app.ai.parser import parse_ai


class MemoryAgent:

    @staticmethod
    def think(message: str):

        try:
            response = ask_memory(message)

            return parse_ai(response)

        except Exception as e:

            print("===== MEMORY ERROR =====")
            print(type(e).__name__)
            print(str(e))
            print("========================")

            return {
                "save": False
            }
