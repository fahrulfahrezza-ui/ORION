from app.providers.openrouter import ask_agent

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

print("===== RAW MODEL =====")
result = ask_agent(messages)
print(result)
print("=====================")
