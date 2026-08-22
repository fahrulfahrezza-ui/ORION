from app.database.database import SessionLocal
from app.models.schedule import Schedule


def create_schedule(
    user_id,
    title,
    description,
    event_time,
):
    db = SessionLocal()

    schedule = Schedule(
        user_id=user_id,
        title=title,
        description=description,
        event_time=event_time,
    )

    db.add(schedule)
    db.commit()
    db.refresh(schedule)
    db.close()

    return schedule


def get_all_schedules(user_id):
    db = SessionLocal()

    schedules = (
        db.query(Schedule)
        .filter(Schedule.user_id == user_id)
        .order_by(Schedule.event_time.asc())
        .all()
    )

    db.close()

    return schedules
