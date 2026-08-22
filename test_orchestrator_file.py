from app.services.orchestrator import process_message
from types import SimpleNamespace

user = SimpleNamespace(id=2)

print("===== ORCHESTRATOR FILE TEST =====")
print("USER ID:", user.id)
print("MESSAGE: Lihat semua file")

try:
    result = process_message(
        user=user,
        message="Lihat semua file",
    )

    print("\n===== RESULT =====")
    print(result)
    print("==================")

except Exception as e:
    print("\n===== ERROR =====")
    print(type(e).__name__)
    print(str(e))
    print("================")
