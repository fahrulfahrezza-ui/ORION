from datetime import datetime
import asyncio
import time

from app.repositories.reminder_repository import (
get_pending_reminders,
mark_as_sent,
)

from app.services.telegram_user_service import TelegramUserService
from app.services.telegram_sender import TelegramSender

def run_scheduler():

    print("Reminder Scheduler Running...")

    while True:

        now = datetime.now()

        reminders = get_pending_reminders()

        for reminder in reminders:

            if reminder.remind_at <= now:

                user = TelegramUserService.get_user(
                    reminder.user_id
                )

                if user is None:
                    continue

                message = (
                    "ORION Reminder\n\n"
                    f"Reminder: {reminder.title}\n"
                    f"Waktu: {reminder.remind_at.strftime('%d-%m-%Y %H:%M')}"
                )

                if reminder.description:
                    message += (
                        f"\nKeterangan: {reminder.description}"
                    )

                print("=== DEBUG ===")
                print("User ID     :", user.id)
                print("Telegram ID :", user.telegram_id)
                print("Reminder ID :", reminder.id)
                print("Title       :", reminder.title)

                try:

                    asyncio.run(
                        TelegramSender.send_message(
                            chat_id=user.telegram_id,
                            text=message,
                        )
                    )

                    print("SEND SUCCESS")

                    mark_as_sent(reminder.id)

                    print("MARK SUCCESS")

                    print("=" * 40)
                    print("REMINDER SENT")
                    print("Telegram ID:", user.telegram_id)
                    print("Title      :", reminder.title)
                    print("=" * 40)

                except Exception:

                    import traceback
                    traceback.print_exc()

        time.sleep(30)
