from app.database.database import SessionLocal
from app.models.reminder import Reminder


def create_reminder(
    user_id,
    title,
    description,
    remind_at
):
    db = SessionLocal()

    try:
        reminder = Reminder(
            user_id=user_id,
            title=title,
            description=description,
            remind_at=remind_at
        )

        db.add(reminder)
        db.commit()
        db.refresh(reminder)

        return reminder

    finally:
        db.close()


# =====================================
# Semua reminder (Scheduler)
# =====================================
def get_all_reminders():
    db = SessionLocal()

    try:
        return (
            db.query(Reminder)
            .order_by(Reminder.remind_at.asc())
            .all()
        )

    finally:
        db.close()


# =====================================
# Reminder milik user
# =====================================
def get_user_reminders(user_id):
    db = SessionLocal()

    try:
        return (
            db.query(Reminder)
            .filter(Reminder.user_id == user_id)
            .order_by(Reminder.remind_at.asc())
            .all()
        )

    finally:
        db.close()


# =====================================
# Pending (Scheduler)
# =====================================
def get_pending_reminders():
    db = SessionLocal()

    try:
        return (
            db.query(Reminder)
            .filter(Reminder.status == "pending")
            .order_by(Reminder.remind_at.asc())
            .all()
        )

    finally:
        db.close()


# =====================================
# Pending milik user
# =====================================
def get_user_pending_reminders(user_id):
    db = SessionLocal()

    try:
        return (
            db.query(Reminder)
            .filter(
                Reminder.user_id == user_id,
                Reminder.status == "pending"
            )
            .order_by(Reminder.remind_at.asc())
            .all()
        )

    finally:
        db.close()


# =====================================
# Sent
# =====================================
def mark_as_sent(reminder_id):

    db = SessionLocal()

    try:
        reminder = (
            db.query(Reminder)
            .filter(Reminder.id == reminder_id)
            .first()
        )

        if reminder:
            reminder.status = "sent"
            db.commit()
            db.refresh(reminder)

        db.expunge(reminder) if reminder else None
        db.close()

        return reminder
    
    finally:
        db.close()