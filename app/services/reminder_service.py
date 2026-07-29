from app.repositories.reminder_repository import (
    create_reminder,
    get_all_reminders,
    get_pending_reminders,
    mark_as_done
)


def add_reminder(title, description, remind_at):
    return create_reminder(
        title=title,
        description=description,
        remind_at=remind_at
    )


def get_reminders():
    return get_all_reminders()


def get_pending():
    return get_pending_reminders()


def complete_reminder(reminder_id):
    return mark_as_done(reminder_id)