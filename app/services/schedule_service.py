from app.repositories.schedule_repository import (
    create_schedule,
    get_all_schedules
)


def add_schedule(title, description, event_time):
    return create_schedule(
        title=title,
        description=description,
        event_time=event_time
    )


def get_schedules():
    return get_all_schedules()