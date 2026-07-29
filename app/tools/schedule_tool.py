from app.services.schedule_service import (
    add_schedule,
    get_schedules
)


class ScheduleTool:

    def add_schedule(self, title, description, event_time):

        schedule = add_schedule(
            title=title,
            description=description,
            event_time=event_time
        )

        return {
            "success": True,
            "message": f'Jadwal "{schedule.title}" berhasil ditambahkan.',
            "schedule_id": schedule.id
        }

    def get_schedules(self):
        return get_schedules()