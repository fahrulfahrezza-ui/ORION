from app.providers.openrouter import ask_agent
from app.ai.parser import parse_ai

messages = [
    {
        "role": "system",
        "content": """Kamu adalah ORION, AI Assistant pribadi.

TUGAS:
Tentukan satu intent dan satu tool berdasarkan pesan user.

OUTPUT WAJIB:
JSON valid saja.
Tidak boleh markdown.
Tidak boleh penjelasan di luar JSON.

FORMAT:
{"intent":"","tool":"","response":"","data":{}}

TOOLS:
chat
memory
profile
finance
schedule
reminder
note
knowledge
file

INTENTS:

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

ATURAN ROUTING:

"Lihat semua file"
=> {"intent":"GET_FILES","tool":"file","response":"","data":{}}

"Hapus file nomor 1"
=> {"intent":"DELETE_FILE","tool":"file","response":"","data":{"file_id":1}}

"Simpan file materi.pdf"
=> {"intent":"ADD_FILE","tool":"file","response":"","data":{"filename":"materi.pdf"}}

Gunakan hanya satu intent.
Gunakan hanya satu tool.
Field data harus selalu object JSON."""
    },
    {
        "role": "user",
        "content": "Lihat semua file"
    }
]

print("===== TEST COMPACT SYSTEM PROMPT =====")

raw = ask_agent(messages)

print("===== RAW =====")
print(repr(raw))
print("================")

parsed = parse_ai(raw)

print("===== PARSED =====")
print(parsed)
print("==================")
