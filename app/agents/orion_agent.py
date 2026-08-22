from app.providers.openrouter import ask_agent
from app.ai.parser import parse_ai
from app.ai.prompts import SYSTEM_PROMPT

from app.services.memory_service import (
    get_all_memories,
)


class OrionAgent:

    @staticmethod
    def think(
        user,
        message: str,
    ):

        memories = get_all_memories(
            user_id=user.id,
        )

        memory_text = ""

        if memories:

            memory_text = "\n\nUser Memory:\n"

            for item in memories:

                memory_text += (
                    f"- {item.key}: {item.value}\n"
                )

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT + memory_text,
            },
            {
                "role": "user",
                "content": message,
            },
        ]

        try:

            response = ask_agent(messages)

            return parse_ai(response)

        except Exception as e:

            print("===== AGENT ERROR =====")
            print(type(e).__name__)
            print(str(e))
            print("=======================")

            return {
                "intent": "CHAT",
                "tool": "chat",
                "response": "Maaf, layanan AI sedang terkena batas penggunaan. Silakan coba lagi nanti.",
                "data": {},
            }