from openai import OpenAI
from app.core.config import settings
from app.ai.prompts import SYSTEM_PROMPT

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=settings.OPENROUTER_API_KEY,
)


def ask_agent(message: str):
    """
    Digunakan oleh OrionAgent.
    Output harus JSON.
    """

    response = client.chat.completions.create(
        model=settings.MODEL,
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": message
            }
        ]
    )

    return response.choices[0].message.content


def ask_chat(prompt: str):
    """
    Digunakan oleh RAG Chat.
    Output berupa jawaban biasa.
    """

    response = client.chat.completions.create(
        model=settings.MODEL,
        temperature=0.2,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content