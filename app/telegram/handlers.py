from telegram import Update
from telegram.ext import ContextTypes

from app.services.orchestrator import process_message
from app.services.telegram_user_service import TelegramUserService


async def message_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):

    user = update.effective_user

    # Auto register user Telegram
    TelegramUserService.register(
        telegram_id=str(user.id),
        username=user.username or "",
        first_name=user.first_name or "",
        last_name=user.last_name or "",
    )

    # Pesan dari user
    message = update.message.text

    # Proses AI
    reply = process_message(message)

    # Balas ke Telegram
    await update.message.reply_text(reply)