from app.services.knowledge_service import (
    add_knowledge,
    get_knowledge,
    find_knowledge,
    remove_knowledge
)


class KnowledgeTool:

    def add_knowledge(self, title, content, source="manual"):

        item = add_knowledge(
            title=title,
            content=content,
            source=source
        )

        return {
            "success": True,
            "message": "Knowledge berhasil disimpan.",
            "knowledge": item
        }

    def get_knowledge(self):
        return get_knowledge()

    def search_knowledge(self, keyword):
        return find_knowledge(keyword)

    def delete_knowledge(self, knowledge_id):

        success = remove_knowledge(knowledge_id)

        if success:
            return {
                "success": True,
                "message": "Knowledge berhasil dihapus."
            }

        return {
            "success": False,
            "message": "Knowledge tidak ditemukan."
        }