from threading import Thread

from telegram.ext import (
ApplicationBuilder,
MessageHandler,
filters,
)

from app.core.config import settings
from app.telegram.handlers import message_handler
from app.scheduler.reminder_scheduler import run_scheduler

def run_bot():

    # =====================================
    # START REMINDER SCHEDULER
    # =====================================

    scheduler_thread = Thread(
        target=run_scheduler,
        daemon=True,
    )

    scheduler_thread.start()

    # =====================================
    # START TELEGRAM BOT
    # =====================================

    app = (
        ApplicationBuilder()
        .token(settings.TELEGRAM_BOT_TOKEN)
        .build()
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            message_handler,
        )
    )

    print("ORION Telegram Bot Running...")
    print("Reminder Scheduler Running...")

    app.run_polling()
