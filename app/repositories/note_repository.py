from app.database.database import SessionLocal
from app.models.note import Note


def create_note(
    user_id: int,
    title: str,
    content: str
):
    db = SessionLocal()

    note = Note(
        user_id=user_id,
        title=title,
        content=content
    )

    db.add(note)
    db.commit()
    db.refresh(note)
    db.close()

    return note


def get_notes(user_id: int):
    db = SessionLocal()

    notes = (
        db.query(Note)
        .filter(Note.user_id == user_id)
        .order_by(Note.created_at.desc())
        .all()
    )

    db.close()

    return notes


def get_note_by_id(
    user_id: int,
    note_id: int
):
    db = SessionLocal()

    note = (
        db.query(Note)
        .filter(
            Note.id == note_id,
            Note.user_id == user_id
        )
        .first()
    )

    db.close()

    return note


def delete_note(
    user_id: int,
    note_id: int
):
    db = SessionLocal()

    note = (
        db.query(Note)
        .filter(
            Note.id == note_id,
            Note.user_id == user_id
        )
        .first()
    )

    if note is None:
        db.close()
        return False

    db.delete(note)
    db.commit()
    db.close()

    return True
