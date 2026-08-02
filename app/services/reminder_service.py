from app.repositories.reminder_repository import (
    create_reminder,
    get_all_reminders,
    get_user_reminders,
    get_pending_reminders,
    get_user_pending_reminders,
    mark_as_sent
)


# =====================================
# Tambah Reminder
# =====================================
def add_reminder(
    user_id,
    title,
    description,
    remind_at
):
    return create_reminder(
        user_id=user_id,
        title=title,
        description=description,
        remind_at=remind_at
    )


# =====================================
# Semua Reminder
# =====================================
def get_reminders():
    return get_all_reminders()


# =====================================
# Reminder User
# =====================================
def get_my_reminders(user_id):
    return get_user_reminders(user_id)


# =====================================
# Pending Semua User
# =====================================
def get_pending():
    return get_pending_reminders()


# =====================================
# Pending User
# =====================================
def get_my_pending(user_id):
    return get_user_pending_reminders(user_id)


# =====================================
# Tandai Sudah Terkirim
# =====================================
def complete_reminder(reminder_id):
    return mark_as_sent(reminder_id)