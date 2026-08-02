from app.tools.registry import TOOLS

from app.tools.executors.chat_executor import ChatExecutor
from app.tools.executors.memory_executor import MemoryExecutor
from app.tools.executors.finance_executor import FinanceExecutor
from app.tools.executors.schedule_executor import ScheduleExecutor
from app.tools.executors.reminder_executor import ReminderExecutor
from app.tools.executors.profile_executor import ProfileExecutor
from app.tools.executors.note_executor import NoteExecutor
from app.tools.executors.knowledge_executor import KnowledgeExecutor
from app.tools.executors.file_executor import FileExecutor


class ToolManager:

    @staticmethod
    def execute(
        user,
        agent_result,
    ):

        tool_name = agent_result["tool"]
        intent = agent_result["intent"]
        data = agent_result["data"]

        if tool_name == "chat":
            return ChatExecutor.execute(agent_result)

        tool = TOOLS.get(tool_name)

        if tool is None:
            return "Tool tidak ditemukan."

        if tool_name == "memory":
            return MemoryExecutor.execute(
                user=user,
                intent=intent,
                data=data,
                agent_result=agent_result,
            )

        if tool_name == "finance":
            return FinanceExecutor.execute(
                intent=intent,
                data=data,
                agent_result=agent_result,
            )

        if tool_name == "schedule":
            return ScheduleExecutor.execute(
                intent=intent,
                data=data,
                agent_result=agent_result,
            )

        if tool_name == "reminder":
            return ReminderExecutor.execute(
                tool=tool,
                user=user,
                intent=intent,
                data=data,
                agent_result=agent_result,
            )

        if tool_name == "profile":
            return ProfileExecutor.execute(
                intent=intent,
                data=data,
                agent_result=agent_result,
            )

        if tool_name == "note":
            return NoteExecutor.execute(
                intent=intent,
                data=data,
                agent_result=agent_result,
            )

        if tool_name == "knowledge":
            return KnowledgeExecutor.execute(
                intent=intent,
                data=data,
                agent_result=agent_result,
            )

        if tool_name == "file":
            return FileExecutor.execute(
                intent=intent,
                data=data,
                agent_result=agent_result,
            )

        return agent_result["response"]