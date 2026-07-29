from app.database.database import SessionLocal
from app.models.schedule import Schedule


def create_schedule(title, description, event_time):
    db = SessionLocal()

    schedule = Schedule(
        title=title,
        description=description,
        event_time=event_time
    )

    db.add(schedule)
    db.commit()
    db.refresh(schedule)
    db.close()

    return schedule


def get_all_schedules():
    db = SessionLocal()

    schedules = (
        db.query(Schedule)
        .order_by(Schedule.event_time.asc())
        .all()
    )

    db.close()

    return schedules