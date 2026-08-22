from app.repositories.profile_repository import (
    get_profile,
    create_profile,
    update_profile
)


def get_user_profile(user_id):
    return get_profile(user_id)


def create_user_profile(
    user_id,
    name=None,
    nickname=None,
    email=None,
    phone=None,
    language="id",
    timezone="Asia/Jakarta",
    currency="IDR"
):
    return create_profile(
        user_id=user_id,
        name=name,
        nickname=nickname,
        email=email,
        phone=phone,
        language=language,
        timezone=timezone,
        currency=currency
    )


def update_user_profile(
    user_id,
    **kwargs
):
    return update_profile(
        user_id=user_id,
        **kwargs
    )
