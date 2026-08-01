from app.repositories.telegram_user_repository import TelegramUserRepository


class TelegramUserService:

    @staticmethod
    def register(
        telegram_id: str,
        username: str,
        first_name: str,
        last_name: str,
    ):

        user = TelegramUserRepository.get_by_telegram_id(
            telegram_id
        )

        if user:
            return user

        return TelegramUserRepository.create(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
            last_name=last_name,
        )