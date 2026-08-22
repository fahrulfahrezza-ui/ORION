from app.database.database import SessionLocal
from app.models.knowledge import Knowledge


def create_knowledge(
    user_id: int,
    title: str,
    content: str,
    source="manual"
):

    db = SessionLocal()

    item = Knowledge(
        user_id=user_id,
        title=title,
        content=content,
        source=source
    )

    db.add(item)
    db.commit()
    db.refresh(item)
    db.close()

    return item


def get_all_knowledge(user_id: int):

    db = SessionLocal()

    items = (
        db.query(Knowledge)
        .filter(Knowledge.user_id == user_id)
        .order_by(Knowledge.created_at.desc())
        .all()
    )

    db.close()

    return items


def search_knowledge(
    user_id: int,
    keyword: str
):

    db = SessionLocal()

    items = (
        db.query(Knowledge)
        .filter(
            Knowledge.user_id == user_id,
            Knowledge.title.contains(keyword) |
            Knowledge.content.contains(keyword)
        )
        .all()
    )

    db.close()

    return items


def delete_knowledge(
    user_id: int,
    knowledge_id: int
):

    db = SessionLocal()

    item = (
        db.query(Knowledge)
        .filter(
            Knowledge.id == knowledge_id,
            Knowledge.user_id == user_id
        )
        .first()
    )

    if item is None:
        db.close()
        return False

    db.delete(item)
    db.commit()
    db.close()

    return True
