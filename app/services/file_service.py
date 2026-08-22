from app.repositories.file_repository import (
    create_file,
    get_all_files,
    delete_file
)


def add_file(
    user_id: int,
    filename: str,
    filepath: str,
    filetype: str
):
    return create_file(
        user_id=user_id,
        filename=filename,
        filepath=filepath,
        filetype=filetype
    )


def get_files(user_id: int):
    return get_all_files(
        user_id=user_id
    )


def remove_file(
    user_id: int,
    file_id: int
):
    return delete_file(
        user_id=user_id,
        file_id=file_id
    )