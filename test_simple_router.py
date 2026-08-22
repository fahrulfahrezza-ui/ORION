from app.providers.openrouter import ask_agent
from app.ai.parser import parse_ai

messages = [
    {
        "role": "system",
        "content": """Kamu adalah router tool.
Balas HANYA JSON valid.
Untuk perintah "Lihat semua file", WAJIB gunakan:
{"intent":"GET_FILES","tool":"file","response":"","data":{}}"""
    },
    {
        "role": "user",
        "content": "Lihat semua file"
    }
]

print("===== TEST PROMPT SEDERHANA =====")

raw = ask_agent(messages)

print("===== RAW =====")
print(repr(raw))
print("================")

parsed = parse_ai(raw)

print("===== PARSED =====")
print(parsed)
print("==================")
