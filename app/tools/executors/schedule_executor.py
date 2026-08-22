from datetime import datetime

from app.tools.registry import TOOLS


class ScheduleExecutor:

    @staticmethod
    def execute(
        user,
        intent,
        data,
        agent_result,
    ):

        tool = TOOLS["schedule"]

        # ==========================
        # ADD SCHEDULE
        # ==========================
        if intent == "ADD_SCHEDULE":

            result = tool.add_schedule(
                user_id=user.id,
                title=data["title"],
                description=data.get("description", ""),
                event_time=datetime.fromisoformat(
                    data["event_time"]
                ),
            )

            return result["message"]

        # ==========================
        # GET SCHEDULE
        # ==========================
        elif intent == "GET_SCHEDULE":

            schedules = tool.get_schedules(
                user_id=user.id
            )

            if not schedules:
                return "Belum ada jadwal."

            text = []

            for item in schedules:

                waktu = item.event_time.strftime(
                    "%d-%m-%Y %H:%M"
                )

                text.append(
                    f"{waktu} | {item.title}"
                )

            return "\n".join(text)

        return agent_result["response"]
