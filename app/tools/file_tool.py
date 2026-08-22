from app.services.file_service import (
    add_file,
    get_files,
    remove_file
)


class FileTool:

    def add_file(
        self,
        user_id,
        filename,
        filepath,
        filetype
    ):
        item = add_file(
            user_id=user_id,
            filename=filename,
            filepath=filepath,
            filetype=filetype
        )

        return {
            "success": True,
            "message": "File berhasil disimpan.",
            "file": item
        }

    def get_files(self, user_id):

        return get_files(
            user_id=user_id
        )

    def delete_file(
        self,
        user_id,
        file_id
    ):

        success = remove_file(
            user_id=user_id,
            file_id=file_id
        )

        if success:
            return {
                "success": True,
                "message": "File berhasil dihapus."
            }

        return {
            "success": False,
            "message": "File tidak ditemukan."
        }