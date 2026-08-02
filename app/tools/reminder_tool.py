from app.services.reminder_service import (
    add_reminder,
    get_reminders,
    get_my_reminders,
    get_pending,
    get_my_pending,
    complete_reminder
)


class ReminderTool:

    # =====================================
    # Tambah Reminder
    # =====================================
    def add_reminder(
        self,
        user_id,
        title,
        description,
        remind_at
    ):

        reminder = add_reminder(
            user_id=user_id,
            title=title,
            description=description,
            remind_at=remind_at
        )

        return {
            "success": True,
            "message": f'Reminder "{reminder.title}" berhasil ditambahkan.',
            "reminder_id": reminder.id
        }

    # =====================================
    # Semua Reminder (Admin/Scheduler)
    # =====================================
    def get_reminders(self):
        return get_reminders()

    # =====================================
    # Reminder Milik User
    # =====================================
    def get_my_reminders(self, user_id):
        return get_my_reminders(user_id)

    # =====================================
    # Pending Semua User
    # =====================================
    def get_pending(self):
        return get_pending()

    # =====================================
    # Pending Milik User
    # =====================================
    def get_my_pending(self, user_id):
        return get_my_pending(user_id)

    # =====================================
    # Tandai Sudah Terkirim
    # =====================================
    def complete(self, reminder_id):
        return complete_reminder(reminder_id)