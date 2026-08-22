from app.services.conversation_service import ConversationService
from types import SimpleNamespace

user = SimpleNamespace(id=2)

print("===== CONVERSATION HISTORY =====")

history = ConversationService.get_history(
    user_id=user.id,
    limit=10,
)

for i, item in enumerate(history, start=1):
    print(f"{i}. {item.role}: {item.message}")

print("===============================")
