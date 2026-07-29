from app.tools.memory_tool import MemoryTool
from app.tools.finance_tool import FinanceTool
from app.tools.schedule_tool import ScheduleTool
from app.tools.reminder_tool import ReminderTool
from app.tools.profile_tool import ProfileTool
from app.tools.note_tool import NoteTool
from app.tools.knowledge_tool import KnowledgeTool
from app.tools.file_tool import FileTool


TOOLS = {
    "memory": MemoryTool(),
    "finance": FinanceTool(),
    "schedule": ScheduleTool(),
    "reminder": ReminderTool(),
    "profile": ProfileTool(),
    "note": NoteTool(),\
    "knowledge": KnowledgeTool(),
    "file": FileTool()
}