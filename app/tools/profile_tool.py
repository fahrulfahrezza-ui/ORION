from app.services.profile_service import (
    get_user_profile,
    create_user_profile,
    update_user_profile
)


class ProfileTool:

    def get_profile(self, user_id):
        return get_user_profile(user_id)


    def create_profile(
        self,
        user_id,
        name=None,
        nickname=None,
        email=None,
        phone=None,
        language="id",
        timezone="Asia/Jakarta",
        currency="IDR"
    ):

        profile = create_user_profile(
            user_id=user_id,
            name=name,
            nickname=nickname,
            email=email,
            phone=phone,
            language=language,
            timezone=timezone,
            currency=currency
        )

        return {
            "success": True,
            "message": "Profile berhasil dibuat.",
            "profile": profile
        }


    def update_profile(
        self,
        user_id,
        **kwargs
    ):

        profile = update_user_profile(
            user_id=user_id,
            **kwargs
        )

        return {
            "success": True,
            "message": "Profile berhasil diperbarui.",
            "profile": profile
        }
