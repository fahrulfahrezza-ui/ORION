from app.repositories.file_repository import (
    create_file,
    get_all_files,
    delete_file
)


def add_file(filename, filepath, filetype):
    return create_file(
        filename=filename,
        filepath=filepath,
        filetype=filetype
    )


def get_files():
    return get_all_files()


def remove_file(file_id):
    return delete_file(file_id)