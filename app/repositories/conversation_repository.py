from app.database.database import SessionLocal
from app.models.conversation import Conversation


class ConversationRepository:

    @staticmethod
    def add_message(
        user_id: int,
        role: str,
        message: str,
    ):

        db = SessionLocal()

        try:

            chat = Conversation(
                user_id=user_id,
                role=role,
                message=message,
            )

            db.add(chat)

            db.commit()

            db.refresh(chat)

            return chat

        finally:
            db.close()

    @staticmethod
    def get_last_messages(
        user_id: int,
        limit: int = 10,
    ):

        db = SessionLocal()

        try:

            messages = (
                db.query(Conversation)
                .filter(
                    Conversation.user_id == user_id
                )
                .order_by(
                    Conversation.created_at.desc()
                )
                .limit(limit)
                .all()
            )

            return list(reversed(messages))

        finally:
            db.close()

    @staticmethod
    def clear(
        user_id: int,
    ):

        db = SessionLocal()

        try:

            (
                db.query(Conversation)
                .filter(
                    Conversation.user_id == user_id
                )
                .delete()
            )

            db.commit()

        finally:
            db.close()