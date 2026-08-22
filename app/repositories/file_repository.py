from app.database.database import SessionLocal
from app.models.file import File


def create_file(
    user_id: int,
    filename: str,
    filepath: str,
    filetype: str
):
    db = SessionLocal()

    item = File(
        user_id=user_id,
        filename=filename,
        filepath=filepath,
        filetype=filetype
    )

    db.add(item)
    db.commit()
    db.refresh(item)
    db.close()

    return item


def get_all_files(user_id: int):
    db = SessionLocal()

    items = (
        db.query(File)
        .filter(File.user_id == user_id)
        .order_by(File.created_at.desc())
        .all()
    )

    db.close()

    return items


def delete_file(
    user_id: int,
    file_id: int
):
    db = SessionLocal()

    item = (
        db.query(File)
        .filter(
            File.id == file_id,
            File.user_id == user_id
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