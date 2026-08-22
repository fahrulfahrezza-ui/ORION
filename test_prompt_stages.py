from app.providers.openrouter import ask_agent
from app.ai.parser import parse_ai
from app.ai.prompts import SYSTEM_PROMPT

def test(name, prompt):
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

    print("\n==============================")
    print(name)
    print("PROMPT LENGTH:", len(prompt))
    print("==============================")

    raw = ask_agent(messages)

    print("RAW:")
    print(repr(raw))

    print("\nPARSED:")
    print(parse_ai(raw))


# TEST 1
test(
    "TEST 1 - AWAL SYSTEM PROMPT",
    SYSTEM_PROMPT[:3000]
)


# TEST 2
test(
    "TEST 2 - BAGIAN FILE",
    """
Kamu adalah ORION.

Selalu balas dalam JSON valid.

Tools:
chat
memory
profile
finance
schedule
reminder
note
knowledge
file

Intents:
CHAT
SAVE_MEMORY
READ_MEMORY
GET_PROFILE
UPDATE_PROFILE
ADD_EXPENSE
ADD_INCOME
GET_TRANSACTIONS
ADD_SCHEDULE
GET_SCHEDULE
ADD_REMINDER
GET_REMINDERS
ADD_NOTE
GET_NOTES
DELETE_NOTE
ADD_KNOWLEDGE
GET_KNOWLEDGE
SEARCH_KNOWLEDGE
ASK_KNOWLEDGE
DELETE_KNOWLEDGE
ADD_FILE
GET_FILES
DELETE_FILE

ATURAN FILE:

Jika user mengatakan:
"Lihat semua file"

WAJIB gunakan:

{"intent":"GET_FILES","tool":"file","response":"","data":{}}

Output HARUS JSON valid.
""",
)


# TEST 3
test(
    "TEST 3 - FULL SYSTEM PROMPT",
    SYSTEM_PROMPT
)
