from app.database.database import SessionLocal
from app.models.telegram_user import TelegramUser


class TelegramUserRepository:

    @staticmethod
    def get_by_id(user_id: int):

        db = SessionLocal()

        try:

            return (
                db.query(TelegramUser)
                .filter(
                    TelegramUser.id == user_id
                )
                .first()
            )

        finally:
            db.close()

    @staticmethod
    def get_by_telegram_id(telegram_id: str):

        db = SessionLocal()

        try:

            return (
                db.query(TelegramUser)
                .filter(
                    TelegramUser.telegram_id == telegram_id
                )
                .first()
            )

        finally:
            db.close()

    @staticmethod
    def create(
        telegram_id: str,
        username: str,
        first_name: str,
        last_name: str,
    ):

        db = SessionLocal()

        try:

            user = TelegramUser(
                telegram_id=telegram_id,
                username=username,
                first_name=first_name,
                last_name=last_name,
            )

            db.add(user)

            db.commit()

            db.refresh(user)

            return user

        finally:
            db.close()