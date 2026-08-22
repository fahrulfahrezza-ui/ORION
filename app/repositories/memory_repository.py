from sqlalchemy.orm import Session

from app.models.memory import Memory


def save_memory(
    db: Session,
    user_id: int,
    key: str,
    value: str,
):

    memory = (
        db.query(Memory)
        .filter(
            Memory.user_id == user_id,
            Memory.key == key,
        )
        .first()
    )

    if memory:

        memory.value = value

    else:

        memory = Memory(
            user_id=user_id,
            key=key,
            value=value,
        )

        db.add(memory)

    db.commit()


def get_memory(
    db: Session,
    user_id: int,
    key: str,
):

    return (
        db.query(Memory)
        .filter(
            Memory.user_id == user_id,
            Memory.key == key,
        )
        .first()
    )

def get_all_memories(
    db: Session,
    user_id: int,
):

    return (
        db.query(Memory)
        .filter(
            Memory.user_id == user_id,
        )
        .all()
    )