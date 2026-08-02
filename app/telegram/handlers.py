from telegram import Update
from telegram.ext import ContextTypes

from app.services.orchestrator import process_message
from app.services.telegram_user_service import TelegramUserService


async def message_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    # ==========================
    # Data User Telegram
    # ==========================
    telegram_user = update.effective_user

    # ==========================
    # Register / Ambil User
    # ==========================
    user = TelegramUserService.register(
        telegram_id=str(telegram_user.id),
        username=telegram_user.username or "",
        first_name=telegram_user.first_name or "",
        last_name=telegram_user.last_name or "",
    )

    # ==========================
    # Pesan User
    # ==========================
    message = update.message.text

    # ==========================
    # Proses ORION
    # ==========================
    reply = process_message(
           user=user,
           message=message,
    )
    # ==========================
    # Balas ke Telegram
    # ==========================
    print("===== SEND TELEGRAM =====")
    print(type(reply))
    print(repr(reply))
    print("=========================")

    await update.message.reply_text(str(reply))