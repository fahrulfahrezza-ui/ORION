from app.tools.registry import TOOLS


class ProfileExecutor:

    @staticmethod
    def execute(
        user,
        intent,
        data,
        agent_result,
    ):

        tool = TOOLS["profile"]

        # ==========================
        # GET PROFILE
        # ==========================
        if intent == "GET_PROFILE":

            profile = tool.get_profile(
                user_id=user.id
            )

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

        # ==========================
        # CREATE PROFILE
        # ==========================
        elif intent == "CREATE_PROFILE":

            result = tool.create_profile(
                user_id=user.id,
                **data
            )

            return result["message"]

        # ==========================
        # UPDATE PROFILE
        # ==========================
        elif intent == "UPDATE_PROFILE":

            result = tool.update_profile(
                user_id=user.id,
                **data
            )

            return result["message"]

        return agent_result["response"]
