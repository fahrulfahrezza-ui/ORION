from app.database.database import SessionLocal
from app.models.knowledge import Knowledge


def create_knowledge(title, content, source="manual"):

    db = SessionLocal()

    item = Knowledge(
        title=title,
        content=content,
        source=source
    )

    db.add(item)
    db.commit()
    db.refresh(item)
    db.close()

    return item


def get_all_knowledge():

    db = SessionLocal()

    items = (
        db.query(Knowledge)
        .order_by(Knowledge.created_at.desc())
        .all()
    )

    db.close()

    return items


def search_knowledge(keyword):

    db = SessionLocal()

    items = (
        db.query(Knowledge)
        .filter(
            Knowledge.title.contains(keyword) |
            Knowledge.content.contains(keyword)
        )
        .all()
    )

    db.close()

    return items


def delete_knowledge(knowledge_id):

    db = SessionLocal()

    item = (
        db.query(Knowledge)
        .filter(Knowledge.id == knowledge_id)
        .first()
    )

    if item is None:
        db.close()
        return False

    db.delete(item)
    db.commit()
    db.close()

    return True