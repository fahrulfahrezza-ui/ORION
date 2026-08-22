from app.services.schedule_service import (
    add_schedule,
    get_schedules,
)


class ScheduleTool:

    def add_schedule(
        self,
        user_id,
        title,
        description,
        event_time,
    ):

        schedule = add_schedule(
            user_id=user_id,
            title=title,
            description=description,
            event_time=event_time,
        )

        return {
            "success": True,
            "message": f'Jadwal "{schedule.title}" berhasil ditambahkan.',
            "schedule_id": schedule.id,
        }

    def get_schedules(self, user_id):
        return get_schedules(user_id)
