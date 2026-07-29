from datetime import datetime

from app.services.schedule_service import (
    add_schedule,
    get_schedules
)


def main():

    add_schedule(
        title="Rapat HIMAPIPA",
        description="Rapat mingguan",
        event_time=datetime(2026, 7, 1, 19, 0)
    )

    schedules = get_schedules()

    print("=== SCHEDULE ===")

    for item in schedules:
        print(
            item.id,
            item.title,
            item.event_time,
            item.description
        )


if __name__ == "__main__":
    main()