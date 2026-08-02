from app.repositories.conversation_repository import (
    ConversationRepository,
)


class ConversationService:

    @staticmethod
    def add_user_message(
        user_id: int,
        message: str,
    ):

        return ConversationRepository.add_message(
            user_id=user_id,
            role="user",
            message=message,
        )

    @staticmethod
    def add_assistant_message(
        user_id: int,
        message: str,
    ):

        return ConversationRepository.add_message(
            user_id=user_id,
            role="assistant",
            message=message,
        )

    @staticmethod
    def get_history(
        user_id: int,
        limit: int = 10,
    ):

        return ConversationRepository.get_last_messages(
            user_id=user_id,
            limit=limit,
        )

    @staticmethod
    def clear_history(
        user_id: int,
    ):

        ConversationRepository.clear(
            user_id=user_id,
        )