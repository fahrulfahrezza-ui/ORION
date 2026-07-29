from app.repositories.knowledge_repository import (
    create_knowledge,
    get_all_knowledge,
    search_knowledge,
    delete_knowledge
)


def add_knowledge(title, content, source="manual"):
    return create_knowledge(
        title=title,
        content=content,
        source=source
    )


def get_knowledge():
    return get_all_knowledge()


def find_knowledge(keyword):
    return search_knowledge(keyword)


def remove_knowledge(knowledge_id):
    return delete_knowledge(knowledge_id)