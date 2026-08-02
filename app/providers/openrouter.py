from openai import OpenAI

from app.core.config import settings
from app.ai.prompts import (
    SYSTEM_PROMPT,
    MEMORY_PROMPT,
)

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=settings.OPENROUTER_API_KEY,
)


def ask_agent(messages):

    response = client.chat.completions.create(
        model=settings.MODEL,
        temperature=0.2,
        messages=messages,
    )

    return response.choices[0].message.content

def ask_chat(messages):

    response = client.chat.completions.create(
        model=settings.MODEL,
        temperature=0.2,
        messages=messages,
    )

    return response.choices[0].message.content

def ask_memory(message: str):
    """
    Digunakan oleh MemoryAgent.
    Output harus JSON.
    """

    response = client.chat.completions.create(
        model=settings.MODEL,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": MEMORY_PROMPT,
            },
            {
                "role": "user",
                "content": message,
            },
        ],
    )

    return response.choices[0].message.content