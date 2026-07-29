from app.database.database import SessionLocal
from app.models.profile import Profile


def get_profile():
    db = SessionLocal()

    profile = db.query(Profile).first()

    db.close()

    return profile


def create_profile(
    name=None,
    nickname=None,
    email=None,
    phone=None,
    language="id",
    timezone="Asia/Jakarta",
    currency="IDR"
):
    db = SessionLocal()

    profile = Profile(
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
    db.close()

    return profile


def update_profile(**kwargs):
    db = SessionLocal()

    profile = db.query(Profile).first()

    if profile is None:
        profile = Profile()
        db.add(profile)

    for key, value in kwargs.items():

        if hasattr(profile, key):
            setattr(profile, key, value)

    db.commit()
    db.refresh(profile)
    db.close()

    return profile