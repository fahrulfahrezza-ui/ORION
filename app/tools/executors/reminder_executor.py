from datetime import datetime


class ReminderExecutor:

    @staticmethod
    def execute(
        tool,
        user,
        intent,
        data,
        agent_result,
    ):

        # ==========================
        # ADD REMINDER
        # ==========================
        if intent == "ADD_REMINDER":

            result = tool.add_reminder(
                user_id=user.id,
                title=data["title"],
                description=data.get(
                    "description",
                    ""
                ),
                remind_at=datetime.fromisoformat(
                    data["remind_at"]
                )
            )

            return result["message"]

        # ==========================
        # GET REMINDERS
        # ==========================
        elif intent == "GET_REMINDERS":

            reminders = tool.get_my_reminders(
                user.id
            )

            if not reminders:
                return "Belum ada reminder."

            text = []

            for item in reminders:

                waktu = item.remind_at.strftime(
                    "%d-%m-%Y %H:%M"
                )

                text.append(
                    f"{waktu} | {item.title} | {item.status}"
                )

            return "\n".join(text)

        return agent_result["response"]