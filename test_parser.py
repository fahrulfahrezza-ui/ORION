from app.providers.openrouter import ask_agent
from app.ai.parser import parse_ai

messages = [
    {
        "role": "system",
        "content": """Balas HANYA JSON valid.
Jangan gunakan markdown.
Format wajib:
{"intent":"GET_FILES","tool":"file","response":"","data":{}}"""
    },
    {
        "role": "user",
        "content": "Lihat semua file"
    }
]

raw = ask_agent(messages)

print("===== RAW =====")
print(repr(raw))
print("================")

parsed = parse_ai(raw)

print("===== PARSED =====")
print(parsed)
print("==================")
