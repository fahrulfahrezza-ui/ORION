from app.services.memory_service import remember, recall


class MemoryTool:

    @staticmethod
    def save(key: str, value: str):
        remember(key, value)

    @staticmethod
    def read(key: str):
        return recall(key)