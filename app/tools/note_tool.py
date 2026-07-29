from app.services.note_service import (
    add_note,
    get_all_notes,
    remove_note
)


class NoteTool:

    def add_note(self, title, content):

        note = add_note(
            title=title,
            content=content
        )

        return {
            "success": True,
            "message": "Catatan berhasil disimpan.",
            "note": note
        }

    def get_notes(self):

        return get_all_notes()

    def delete_note(self, note_id):

        success = remove_note(note_id)

        if success:
            return {
                "success": True,
                "message": "Catatan berhasil dihapus."
            }

        return {
            "success": False,
            "message": "Catatan tidak ditemukan."
        }