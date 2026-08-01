from telegram import Update
from telegram.ext import ContextTypes

from app.services.orchestrator import process_message


async def message_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):

    message = update.message.text

    reply = process_message(message)

    await update.message.reply_text(reply)