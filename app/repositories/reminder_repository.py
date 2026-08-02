from app.database.database import SessionLocal
from app.models.reminder import Reminder


def create_reminder(
    user_id,
    title,
    description,
    remind_at
):
    db = SessionLocal()

    reminder = Reminder(
        user_id=user_id,
        title=title,
        description=description,
        remind_at=remind_at
    )

    db.add(reminder)
    db.commit()
    db.refresh(reminder)
    db.close()

    return reminder


# =====================================
# Semua reminder (Scheduler)
# =====================================
def get_all_reminders():
    db = SessionLocal()

    reminders = (
        db.query(Reminder)
        .order_by(Reminder.remind_at.asc())
        .all()
    )

    db.close()

    return reminders


# =====================================
# Reminder milik user
# =====================================
def get_user_reminders(user_id):
    db = SessionLocal()

    reminders = (
        db.query(Reminder)
        .filter(Reminder.user_id == user_id)
        .order_by(Reminder.remind_at.asc())
        .all()
    )

    db.close()

    return reminders


# =====================================
# Pending (Scheduler)
# =====================================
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


# =====================================
# Pending milik user
# =====================================
def get_user_pending_reminders(user_id):
    db = SessionLocal()

    reminders = (
        db.query(Reminder)
        .filter(
            Reminder.user_id == user_id,
            Reminder.status == "pending"
        )
        .order_by(Reminder.remind_at.asc())
        .all()
    )

    db.close()

    return reminders


# =====================================
# Sent
# =====================================
def mark_as_sent(reminder_id):

    db = SessionLocal()

    reminder = (
        db.query(Reminder)
        .filter(Reminder.id == reminder_id)
        .first()
    )

    if reminder:
        reminder.status = "sent"
        db.commit()

    db.close()

    return reminder