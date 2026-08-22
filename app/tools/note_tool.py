from app.services.note_service import (
    add_note,
    get_all_notes,
    remove_note
)


class NoteTool:

    def add_note(
        self,
        user_id,
        title,
        content
    ):

        note = add_note(
            user_id=user_id,
            title=title,
            content=content
        )

        return {
            "success": True,
            "message": "Catatan berhasil disimpan.",
            "note": note
        }

    def get_notes(self, user_id):

        return get_all_notes(
            user_id=user_id
        )

    def delete_note(
        self,
        user_id,
        note_id
    ):

        success = remove_note(
            user_id=user_id,
            note_id=note_id
        )

        if success:
            return {
                "success": True,
                "message": "Catatan berhasil dihapus."
            }

        return {
            "success": False,
            "message": "Catatan tidak ditemukan."
        }
