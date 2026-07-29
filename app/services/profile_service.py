from app.repositories.profile_repository import (
    get_profile,
    create_profile,
    update_profile
)


def get_user_profile():
    return get_profile()


def create_user_profile(
    name=None,
    nickname=None,
    email=None,
    phone=None,
    language="id",
    timezone="Asia/Jakarta",
    currency="IDR"
):
    return create_profile(
        name=name,
        nickname=nickname,
        email=email,
        phone=phone,
        language=language,
        timezone=timezone,
        currency=currency
    )


def update_user_profile(**kwargs):
    return update_profile(**kwargs)