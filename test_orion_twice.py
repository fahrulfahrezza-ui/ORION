from app.agents.orion_agent import OrionAgent
from types import SimpleNamespace

user = SimpleNamespace(id=2)

print("===== TEST 1 =====")

result1 = OrionAgent.think(
    user=user,
    message="Lihat semua file",
)

print(result1)

print("\n===== TEST 2 =====")

result2 = OrionAgent.think(
    user=user,
    message="Lihat semua file",
)

print(result2)

print("\n===== TEST SELESAI =====")
