from app.services.file_service import (
    add_file,
    get_files,
    remove_file
)


class FileTool:

    def add_file(self, filename, filepath, filetype):

        item = add_file(
            filename=filename,
            filepath=filepath,
            filetype=filetype
        )

        return {
            "success": True,
            "message": "File berhasil disimpan.",
            "file": item
        }

    def get_files(self):
        return get_files()

    def delete_file(self, file_id):

        success = remove_file(file_id)

        if success:
            return {
                "success": True,
                "message": "File berhasil dihapus."
            }

        return {
            "success": False,
            "message": "File tidak ditemukan."
        }