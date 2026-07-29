from app.tools.tool_manager import ToolManager


def main():
    print("=== TEST TOOL MANAGER ===")

    agent_result = {
        "tool": "finance",
        "intent": "ADD_EXPENSE",
        "response": "Sedang mencatat pengeluaran...",
        "data": {
            "amount": 30000,
            "category": "Makanan",
            "description": "Mie Ayam"
        }
    }

    result = ToolManager.execute(agent_result)

    print(result)


if __name__ == "__main__":
    main()