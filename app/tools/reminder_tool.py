from app.services.reminder_service import (
    add_reminder,
    get_reminders,
    get_pending,
    complete_reminder
)


class ReminderTool:

    def add_reminder(self, title, description, remind_at):

        reminder = add_reminder(
            title=title,
            description=description,
            remind_at=remind_at
        )

        return {
            "success": True,
            "message": f'Reminder "{reminder.title}" berhasil ditambahkan.',
            "reminder_id": reminder.id
        }

    def get_reminders(self):
        return get_reminders()

    def get_pending(self):
        return get_pending()

    def complete(self, reminder_id):
        return complete_reminder(reminder_id)