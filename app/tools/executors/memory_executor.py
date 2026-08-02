from app.tools.registry import TOOLS


class MemoryExecutor:

    @staticmethod
    def execute(
        user,
        intent,
        data,
        agent_result,
    ):

        tool = TOOLS["memory"]

        # ==========================
        # SAVE MEMORY
        # ==========================
        if intent == "SAVE_MEMORY":

            tool.save(
                user_id=user.id,
                key=data["key"],
                value=data["value"],
            )

            return agent_result["response"]

        # ==========================
        # READ MEMORY
        # ==========================
        elif intent == "READ_MEMORY":

            print("===== MEMORY READ =====")
            print("User ID :", user.id)
            print("Key     :", data["key"])

            value = tool.read(
                user_id=user.id,
                key=data["key"],
            )

            print("Value   :", value)
            print("=======================")

            if value:
                return value

            return "Saya belum mengetahui informasi tersebut."

        return agent_result["response"]