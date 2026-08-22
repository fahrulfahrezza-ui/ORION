from app.database.database import SessionLocal

from app.repositories.memory_repository import (
    save_memory,
    get_memory,
)


def remember(
    user_id: int,
    key: str,
    value: str,
):

    db = SessionLocal()

    try:

        save_memory(
            db=db,
            user_id=user_id,
            key=key,
            value=value,
        )

    finally:

        db.close()


def recall(
    user_id: int,
    key: str,
):

    db = SessionLocal()

    try:

        memory = get_memory(
            db=db,
            user_id=user_id,
            key=key,
        )

        if memory:
            return memory.value

        return None

    finally:

        db.close()

def get_all_memories(
    user_id: int,
):

    db = SessionLocal()

    try:

        from app.repositories.memory_repository import (
            get_all_memories,
        )

        return get_all_memories(
            db=db,
            user_id=user_id,
        )

    finally:

        db.close()