from app.agents.orion_agent import OrionAgent
from app.services.conversation_service import ConversationService
from app.services.memory_service import get_all_memories
from app.ai.prompts import SYSTEM_PROMPT

from types import SimpleNamespace

user = SimpleNamespace(id=2)
message = "Lihat semua file"

history = ConversationService.get_history(
    user_id=user.id,
    limit=10,
)

memories = get_all_memories(
    user_id=user.id,
)

memory_text = ""

if memories:
    memory_text = "\n\nUser Memory:\n"

    for item in memories:
        memory_text += f"- {item.key}: {item.value}\n"

messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT + memory_text,
    }
]

for item in history:
    messages.append(
        {
            "role": item.role,
            "content": item.message,
        }
    )

messages.append(
    {
        "role": "user",
        "content": message,
    }
)

print("===== JUMLAH MESSAGES =====")
print(len(messages))
print("============================")

for i, item in enumerate(messages):
    print(f"\n===== MESSAGE {i} =====")
    print("ROLE:", item["role"])
    print(item["content"])
    print("========================")

