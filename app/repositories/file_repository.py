from app.database.database import SessionLocal
from app.models.file import File


def create_file(filename, filepath, filetype):

    db = SessionLocal()

    item = File(
        filename=filename,
        filepath=filepath,
        filetype=filetype
    )

    db.add(item)
    db.commit()
    db.refresh(item)
    db.close()

    return item


def get_all_files():

    db = SessionLocal()

    items = (
        db.query(File)
        .order_by(File.created_at.desc())
        .all()
    )

    db.close()

    return items


def delete_file(file_id):

    db = SessionLocal()

    item = (
        db.query(File)
        .filter(File.id == file_id)
        .first()
    )

    if item is None:
        db.close()
        return False

    db.delete(item)
    db.commit()
    db.close()

    return True