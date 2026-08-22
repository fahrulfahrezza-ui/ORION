from app.database.database import SessionLocal
from app.models.profile import Profile


def get_profile(user_id):
    db = SessionLocal()

    try:
        return (
            db.query(Profile)
            .filter(Profile.user_id == user_id)
            .first()
        )

    finally:
        db.close()


def create_profile(
    user_id,
    name=None,
    nickname=None,
    email=None,
    phone=None,
    language="id",
    timezone="Asia/Jakarta",
    currency="IDR"
):
    db = SessionLocal()

    try:
        profile = Profile(
            user_id=user_id,
            name=name,
            nickname=nickname,
            email=email,
            phone=phone,
            language=language,
            timezone=timezone,
            currency=currency
        )

        db.add(profile)
        db.commit()
        db.refresh(profile)

        return profile

    finally:
        db.close()


def update_profile(user_id, **kwargs):
    db = SessionLocal()

    try:
        profile = (
            db.query(Profile)
            .filter(Profile.user_id == user_id)
            .first()
        )

        if profile is None:
            profile = Profile(
                user_id=user_id
            )
            db.add(profile)

        for key, value in kwargs.items():

            if hasattr(profile, key):
                setattr(profile, key, value)

        db.commit()
        db.refresh(profile)

        return profile

    finally:
        db.close()
