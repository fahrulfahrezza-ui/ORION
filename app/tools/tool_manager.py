from datetime import datetime

from app.tools.registry import TOOLS


class ToolManager:

    @staticmethod
    def execute(agent_result):

        tool_name = agent_result["tool"]
        intent = agent_result["intent"]
        data = agent_result["data"]

        tool = TOOLS.get(tool_name)

        if tool is None:
            return "Tool tidak ditemukan."

        # ==========================
        # CHAT
        # ==========================
        if tool_name == "chat":
            return agent_result["response"]

        # ==========================
        # MEMORY
        # ==========================
        elif tool_name == "memory":

            if intent == "SAVE_MEMORY":

                tool.save(
                    data["key"],
                    data["value"]
                )

                return agent_result["response"]

            elif intent == "READ_MEMORY":

                value = tool.read(
                    data["key"]
                )

                if value:
                    return value

                return "Saya belum mengetahui informasi tersebut."

        # ==========================
        # FINANCE
        # ==========================
        elif tool_name == "finance":

            if intent == "ADD_EXPENSE":

                result = tool.add_expense(
                    amount=data["amount"],
                    category=data["category"],
                    description=data["description"]
                )

                return result["message"]

            elif intent == "ADD_INCOME":

                result = tool.add_income(
                    amount=data["amount"],
                    category=data["category"],
                    description=data["description"]
                )

                return result["message"]

            elif intent == "GET_TRANSACTIONS":

                transactions = tool.get_transactions()

                if not transactions:
                    return "Belum ada transaksi."

                text = []

                for item in transactions:
                    text.append(
                        f"{item.type.upper()} | Rp{item.amount:,.0f} | {item.category} | {item.description}"
                    )

                return "\n".join(text)

        # ==========================
        # SCHEDULE
        # ==========================
        elif tool_name == "schedule":

            if intent == "ADD_SCHEDULE":

                result = tool.add_schedule(
                    title=data["title"],
                    description=data.get("description", ""),
                    event_time=datetime.fromisoformat(
                        data["event_time"]
                    )
                )

                return result["message"]

            elif intent == "GET_SCHEDULE":

                schedules = tool.get_schedules()

                if not schedules:
                    return "Belum ada jadwal."

                text = []

                for item in schedules:

                    waktu = item.event_time.strftime("%d-%m-%Y %H:%M")

                    text.append(
                        f"{waktu} | {item.title}"
                    )

                return "\n".join(text)

        # ==========================
        # REMINDER
        # ==========================
        elif tool_name == "reminder":

            if intent == "ADD_REMINDER":

                result = tool.add_reminder(
                    title=data["title"],
                    description=data.get("description", ""),
                    remind_at=datetime.fromisoformat(
                        data["remind_at"]
                    )
                )

                return result["message"]

            elif intent == "GET_REMINDERS":

                reminders = tool.get_reminders()

                if not reminders:
                    return "Belum ada reminder."

                text = []

                for item in reminders:

                    waktu = item.remind_at.strftime("%d-%m-%Y %H:%M")

                    text.append(
                        f"{waktu} | {item.title} | {item.status}"
                    )

                return "\n".join(text)
        # ==========================
        # PROFILE
        # ==========================
        elif tool_name == "profile":

            if intent == "GET_PROFILE":

                profile = tool.get_profile()

                if profile is None:
                    return "Profile belum dibuat."

                text = []

                if profile.name:
                    text.append(f"Nama      : {profile.name}")

                if profile.nickname:
                    text.append(f"Nickname  : {profile.nickname}")

                if profile.email:
                    text.append(f"Email     : {profile.email}")

                if profile.phone:
                    text.append(f"Telepon   : {profile.phone}")

                text.append(f"Bahasa    : {profile.language}")
                text.append(f"Timezone  : {profile.timezone}")
                text.append(f"Mata Uang : {profile.currency}")

                return "\n".join(text)

            elif intent == "UPDATE_PROFILE":

                result = tool.update_profile(
                    **data
                )

                return result["message"]

        # ==========================
        # NOTE
        # ==========================
        elif tool_name == "note":

            if intent == "ADD_NOTE":

                result = tool.add_note(
                    title=data["title"],
                    content=data["content"]
                )

                return result["message"]

            elif intent == "GET_NOTES":

                notes = tool.get_notes()

                if not notes:
                    return "Belum ada catatan."

                text = []

                for note in notes:
                    text.append(
                        f"[{note.id}] {note.title}\n{note.content}"
                    )

                return "\n\n".join(text)

            elif intent == "DELETE_NOTE":

                result = tool.delete_note(
                    note_id=data["note_id"]
                )

                return result["message"]

        # ==========================
        # KNOWLEDGE
        # ==========================
        elif tool_name == "knowledge":

            if intent == "ADD_KNOWLEDGE":

                result = tool.add_knowledge(
                    title=data["title"],
                    content=data["content"],
                    source=data.get("source", "manual")
                )

                return result["message"]

            elif intent == "GET_KNOWLEDGE":

                items = tool.get_knowledge()

                if not items:
                    return "Belum ada knowledge."

                text = []

                for item in items:
                    text.append(
                        f"[{item.id}] {item.title}\n{item.content}"
                    )

                return "\n\n".join(text)

            elif intent == "SEARCH_KNOWLEDGE":

                items = tool.search_knowledge(
                    data["keyword"]
                )

                if not items:
                    return "Knowledge tidak ditemukan."

                text = []

                for item in items:
                    text.append(
                        f"[{item.id}] {item.title}\n{item.content}"
                    )

                return "\n\n".join(text)

            elif intent == "DELETE_KNOWLEDGE":

                result = tool.delete_knowledge(
                    data["knowledge_id"]
                )

                return result["message"]

                    # ==========================
        # FILE
        # ==========================
        elif tool_name == "file":

            if intent == "ADD_FILE":

                result = tool.add_file(
                    filename=data["filename"],
                    filepath=data["filepath"],
                    filetype=data["filetype"]
                )

                return result["message"]

            elif intent == "GET_FILES":

                files = tool.get_files()

                if not files:
                    return "Belum ada file."

                text = []

                for item in files:
                    text.append(
                        f"[{item.id}] {item.filename} ({item.filetype})"
                    )

                return "\n".join(text)

            elif intent == "DELETE_FILE":

                result = tool.delete_file(
                    file_id=data["file_id"]
                )

                return result["message"]
            
        return agent_result["response"]