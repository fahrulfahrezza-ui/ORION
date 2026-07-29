from app.repositories.memory_repository import save_memory, get_memory
from app.database.database import SessionLocal


def remember(key: str, value: str):
    db = SessionLocal()

    try:
        save_memory(db, key, value)
    finally:
        db.close()


def recall(key: str):
    db = SessionLocal()

    try:
        memory = get_memory(db, key)

        if memory:
            return memory.value

        return None

    finally:
        db.close()