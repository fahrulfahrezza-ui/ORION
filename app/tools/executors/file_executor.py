from app.tools.registry import TOOLS


class FileExecutor:

    @staticmethod
    def execute(
        user,
        intent,
        data,
        agent_result,
    ):

        tool = TOOLS["file"]

        # ==========================
        # ADD FILE
        # ==========================
        if intent == "ADD_FILE":

            result = tool.add_file(
                user_id=user.id,
                filename=data["filename"],
                filepath=data["filepath"],
                filetype=data["filetype"]
            )

            return result["message"]

        # ==========================
        # GET FILES
        # ==========================
        elif intent == "GET_FILES":

            files = tool.get_files(
                user_id=user.id
            )

            if not files:
                return "Belum ada file."

            text = []

            for item in files:

                text.append(
                    f"[{item.id}] {item.filename} ({item.filetype})"
                )

            return "\n".join(text)

        # ==========================
        # DELETE FILE
        # ==========================
        elif intent == "DELETE_FILE":

            result = tool.delete_file(
                user_id=user.id,
                file_id=data["file_id"]
            )

            return result["message"]

        return agent_result["response"]