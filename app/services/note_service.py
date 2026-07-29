from app.repositories.note_repository import (
    create_note,
    get_notes,
    get_note_by_id,
    delete_note
)


def add_note(title: str, content: str):
    return create_note(
        title=title,
        content=content
    )


def get_all_notes():
    return get_notes()


def get_note(note_id: int):
    return get_note_by_id(note_id)


def remove_note(note_id: int):
    return delete_note(note_id)