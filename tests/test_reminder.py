import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from datetime import datetime

from app.services.reminder_service import (
    add_reminder,
    get_reminders
)


def main():

    print("===== TEST REMINDER =====")

    reminder = add_reminder(
        title="Minum Obat",
        description="Vitamin C",
        remind_at=datetime(2026, 7, 2, 20, 0)
    )

    print("Reminder berhasil ditambahkan.")
    print(reminder)

    print()

    reminders = get_reminders()

    print("===== DAFTAR REMINDER =====")

    for item in reminders:

        print(
            item.id,
            item.title,
            item.description,
            item.remind_at,
            item.status
        )


if __name__ == "__main__":
    main()