from app.database.database import SessionLocal
from app.models.reminder import Reminder


def create_reminder(title, description, remind_at):
    db = SessionLocal()

    reminder = Reminder(
        title=title,
        description=description,
        remind_at=remind_at
    )

    db.add(reminder)
    db.commit()
    db.refresh(reminder)
    db.close()

    return reminder


def get_all_reminders():
    db = SessionLocal()

    reminders = (
        db.query(Reminder)
        .order_by(Reminder.remind_at.asc())
        .all()
    )

    db.close()

    return reminders


def get_pending_reminders():
    db = SessionLocal()

    reminders = (
        db.query(Reminder)
        .filter(Reminder.status == "pending")
        .order_by(Reminder.remind_at.asc())
        .all()
    )

    db.close()

    return reminders


def mark_as_done(reminder_id):
    db = SessionLocal()

    reminder = (
        db.query(Reminder)
        .filter(Reminder.id == reminder_id)
        .first()
    )

    if reminder:
        reminder.status = "done"
        db.commit()

    db.close()

    return reminder