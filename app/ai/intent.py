import json

from app.providers.openrouter import ask_ai


INTENT_PROMPT = """
Kamu adalah ORION.

Tugasmu menentukan intent pengguna.

Jawab HANYA dalam format JSON.

Format:

{
    "intent":"",
    "key":"",
    "value":"",
    "response":""
}

Intent yang tersedia:

CHAT
SAVE_MEMORY
READ_MEMORY

Contoh:

User:
Namaku Fahrezza

Jawaban:
{
    "intent":"SAVE_MEMORY",
    "key":"name",
    "value":"Fahrezza",
    "response":"Baik, saya akan mengingat nama Anda."
}

User:
Siapa nama saya?

Jawaban:
{
    "intent":"READ_MEMORY",
    "key":"name",
    "value":"",
    "response":""
}

User:
Halo Orion

Jawaban:
{
    "intent":"CHAT",
    "key":"",
    "value":"",
    "response":""
}

Jangan gunakan markdown.
Jangan gunakan ```json.
Output HARUS JSON murni.
"""


def detect_intent(message: str):
    prompt = f"""
{INTENT_PROMPT}

User:
{message}
"""

    result = ask_ai(prompt)

    result = (
        result.replace("```json", "")
              .replace("```", "")
              .strip()
    )

    return json.loads(result)