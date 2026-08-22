from app.providers.openrouter import ask_agent
from app.ai.parser import parse_ai
from app.ai.prompts import SYSTEM_PROMPT

messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    },
    {
        "role": "user",
        "content": "Lihat semua file"
    }
]

print("===== TEST TANPA HISTORY =====")

raw = ask_agent(messages)

print("===== RAW =====")
print(repr(raw))
print("================")

parsed = parse_ai(raw)

print("===== PARSED =====")
print(parsed)
print("==================")
