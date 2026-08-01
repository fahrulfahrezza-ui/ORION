from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    filters,
)

from app.core.config import settings
from app.telegram.handlers import message_handler


def run_bot():

    app = (
        ApplicationBuilder()
        .token(settings.TELEGRAM_BOT_TOKEN)
        .build()
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            message_handler
        )
    )

    print("ORION Telegram Bot Running...")

    app.run_polling()