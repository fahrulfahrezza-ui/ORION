from app.providers.openrouter import ask_agent
from app.ai.parser import parse_ai
from app.ai.prompts import SYSTEM_PROMPT

from app.services.conversation_service import (
    ConversationService,
)


class OrionAgent:

    @staticmethod
    def think(
        user,
        message: str,
    ):

        history = ConversationService.get_history(
            user_id=user.id,
            limit=10,
        )

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            }
        ]

        for item in history:

            messages.append(
                {
                    "role": item.role,
                    "content": item.message,
                }
            )

        response = ask_agent(messages)

        return parse_ai(response)