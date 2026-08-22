from app.agents.orion_agent import OrionAgent
from app.services.conversation_service import ConversationService
from app.services.memory_service import get_all_memories

from types import SimpleNamespace

user = SimpleNamespace(id=2)
message = "Lihat semua file"

# Ambil history, tapi sengaja tidak digunakan
history = ConversationService.get_history(
    user_id=user.id,
    limit=10,
)

memories = get_all_memories(
    user_id=user.id,
)

print("===== HISTORY =====")
for item in history:
    print(item.role, ":", item.message)

print("\n===== MEMORY =====")
for item in memories:
    print(item.key, ":", item.value)

print("\n===== ORION AGENT =====")

agent = OrionAgent()

result = agent.think(
    user=user,
    message=message,
)

print("\n===== RESULT =====")
print(result)
print("==================")
