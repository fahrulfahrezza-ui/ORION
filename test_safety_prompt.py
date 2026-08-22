from app.providers.openrouter import ask_agent
from app.ai.parser import parse_ai
from app.ai.prompts import SYSTEM_PROMPT

tests = {
    "FULL": SYSTEM_PROMPT,

    "WITHOUT_DELETE_EXAMPLES": SYSTEM_PROMPT.replace(
        "Hapus file nomor 1",
        "..."
    ).replace(
        "Hapus knowledge nomor 1.",
        "..."
    ).replace(
        "Hapus catatan nomor 1",
        "..."
    ),
}

for name, prompt in tests.items():

    print("\n================================")
    print(name)
    print("LENGTH:", len(prompt))
    print("================================")

    messages = [
        {
            "role": "system",
            "content": prompt
        },
        {
            "role": "user",
            "content": "Lihat semua file"
        }
    ]

    raw = ask_agent(messages)

    print("RAW:")
    print(repr(raw))

    print("\nPARSED:")
    print(parse_ai(raw))
