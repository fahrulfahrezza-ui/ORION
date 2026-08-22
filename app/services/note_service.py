from app.repositories.note_repository import (
    create_note,
    get_notes,
    get_note_by_id,
    delete_note
)


def add_note(
    user_id: int,
    title: str,
    content: str
):
    return create_note(
        user_id=user_id,
        title=title,
        content=content
    )


def get_all_notes(user_id: int):
    return get_notes(user_id)


def get_note(
    user_id: int,
    note_id: int
):
    return get_note_by_id(
        user_id=user_id,
        note_id=note_id
    )


def remove_note(
    user_id: int,
    note_id: int
):
    return delete_note(
        user_id=user_id,
        note_id=note_id
    )
