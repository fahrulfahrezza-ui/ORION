from app.repositories.schedule_repository import (
    create_schedule,
    get_all_schedules,
)


def add_schedule(
    user_id,
    title,
    description,
    event_time,
):
    return create_schedule(
        user_id=user_id,
        title=title,
        description=description,
        event_time=event_time,
    )


def get_schedules(user_id):
    return get_all_schedules(user_id)
