from app.database.database import SessionLocal
from app.models.note import Note


def create_note(title: str, content: str):
    db = SessionLocal()

    note = Note(
        title=title,
        content=content
    )

    db.add(note)
    db.commit()
    db.refresh(note)
    db.close()

    return note


def get_notes():
    db = SessionLocal()

    notes = (
        db.query(Note)
        .order_by(Note.created_at.desc())
        .all()
    )

    db.close()

    return notes


def get_note_by_id(note_id: int):
    db = SessionLocal()

    note = (
        db.query(Note)
        .filter(Note.id == note_id)
        .first()
    )

    db.close()

    return note


def delete_note(note_id: int):
    db = SessionLocal()

    note = (
        db.query(Note)
        .filter(Note.id == note_id)
        .first()
    )

    if note is None:
        db.close()
        return False

    db.delete(note)
    db.commit()
    db.close()

    return True