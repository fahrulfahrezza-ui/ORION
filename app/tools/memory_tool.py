from app.services.memory_service import remember, recall


class MemoryTool:

    @staticmethod
    def save(
        user_id: int,
        key: str,
        value: str,
    ):

        remember(
            user_id=user_id,
            key=key,
            value=value,
        )

    @staticmethod
    def read(
        user_id: int,
        key: str,
    ):

        return recall(
            user_id=user_id,
            key=key,
        )
