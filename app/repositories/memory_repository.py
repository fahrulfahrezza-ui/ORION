from sqlalchemy.orm import Session

from app.models.memory import Memory


def save_memory(db: Session, key: str, value: str):
    memory = db.query(Memory).filter(Memory.key == key).first()

    if memory:
        memory.value = value
    else:
        memory = Memory(
            key=key,
            value=value
        )
        db.add(memory)

    db.commit()


def get_memory(db: Session, key: str):
    return db.query(Memory).filter(Memory.key == key).first()