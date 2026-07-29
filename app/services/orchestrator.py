from app.agents.orion_agent import OrionAgent
from app.tools.tool_manager import ToolManager


def process_message(message: str):

    agent = OrionAgent.think(message)

    print("===== AGENT =====")
    print(agent)
    print("=================")

    return ToolManager.execute(agent)