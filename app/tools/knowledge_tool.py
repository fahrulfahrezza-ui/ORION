from app.services.knowledge_service import (
    add_knowledge,
    get_knowledge,
    find_knowledge,
    remove_knowledge
)


class KnowledgeTool:

    def add_knowledge(
        self,
        user_id,
        title,
        content,
        source="manual"
    ):

        item = add_knowledge(
            user_id=user_id,
            title=title,
            content=content,
            source=source
        )

        return {
            "success": True,
            "message": "Knowledge berhasil disimpan.",
            "knowledge": item
        }

    def get_knowledge(self, user_id):

        return get_knowledge(
            user_id=user_id
        )

    def search_knowledge(
        self,
        user_id,
        keyword
    ):

        return find_knowledge(
            user_id=user_id,
            keyword=keyword
        )

    def delete_knowledge(
        self,
        user_id,
        knowledge_id
    ):

        success = remove_knowledge(
            user_id=user_id,
            knowledge_id=knowledge_id
        )

        if success:
            return {
                "success": True,
                "message": "Knowledge berhasil dihapus."
            }

        return {
            "success": False,
            "message": "Knowledge tidak ditemukan."
        }
