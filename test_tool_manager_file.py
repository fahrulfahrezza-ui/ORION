from app.tools.tool_manager import ToolManager
from types import SimpleNamespace

user = SimpleNamespace(id=2)

agent_result = {
    "intent": "GET_FILES",
    "tool": "file",
    "response": "",
    "data": {}
}

print("===== TOOL MANAGER FILE TEST =====")
print("USER ID:", user.id)
print("INPUT:", agent_result)

try:
    result = ToolManager.execute(
        user=user,
        agent_result=agent_result,
    )

    print("\n===== RESULT =====")
    print(result)
    print("==================")

except Exception as e:
    print("\n===== ERROR =====")
    print(type(e).__name__)
    print(str(e))
    print("================")
