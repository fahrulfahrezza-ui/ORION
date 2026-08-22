from app.agents.orion_agent import OrionAgent
from app.agents.memory_agent import MemoryAgent

from app.tools.registry import TOOLS
from app.tools.tool_manager import ToolManager

from app.services.conversation_service import (
    ConversationService,
)


def process_message(
    user,
    message: str,
):

    # ==========================
    # Simpan pesan user
    # ==========================
    ConversationService.add_user_message(
        user.id,
        message,
    )

    # ==========================
    # Memory Extraction
    # ==========================
    memory = MemoryAgent.think(message)

    print("===== MEMORY =====")
    print(memory)
    print("==================")

    if memory.get("save"):

        TOOLS["memory"].save(
            user_id=user.id,
            key=memory["key"],
            value=memory["value"],
        )

    # ==========================
    # Main Agent
    # ==========================
    agent = OrionAgent.think(
        user=user,
        message=message,
    )

    print("===== AGENT =====")
    print(agent)
    print("=================")

    # ==========================
    # Execute Tool
    # ==========================
    agent["_message"] = message

    reply = ToolManager.execute(
        user=user,
        agent_result=agent,
    )

    print("===== FINAL REPLY =====")
    print(reply)
    print("=======================")

    # ==========================
    # Simpan balasan AI
    # ==========================
    ConversationService.add_assistant_message(
        user.id,
        reply,
    )

    return reply