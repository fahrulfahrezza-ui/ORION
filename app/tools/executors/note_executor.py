from app.tools.registry import TOOLS


class NoteExecutor:

    @staticmethod
    def execute(
        intent,
        data,
        agent_result,
    ):

        tool = TOOLS["note"]

        # ==========================
        # ADD NOTE
        # ==========================
        if intent == "ADD_NOTE":

            result = tool.add_note(
                title=data["title"],
                content=data["content"]
            )

            return result["message"]

        # ==========================
        # GET NOTES
        # ==========================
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

        # ==========================
        # DELETE NOTE
        # ==========================
        elif intent == "DELETE_NOTE":

            result = tool.delete_note(
                note_id=data["note_id"]
            )

            return result["message"]

        return agent_result["response"]