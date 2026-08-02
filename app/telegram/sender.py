from telegram import Bot

from app.core.config import settings


bot = Bot(
    token=settings.TELEGRAM_BOT_TOKEN
)


async def send_message(
    chat_id: str,
    text: str,
):
    await bot.send_message(
        chat_id=chat_id,
        text=text,
    )