from app.repositories.knowledge_repository import (
    create_knowledge,
    get_all_knowledge,
    search_knowledge,
    delete_knowledge
)


def add_knowledge(
    user_id: int,
    title: str,
    content: str,
    source="manual"
):
    return create_knowledge(
        user_id=user_id,
        title=title,
        content=content,
        source=source
    )


def get_knowledge(user_id: int):
    return get_all_knowledge(
        user_id=user_id
    )


def find_knowledge(
    user_id: int,
    keyword: str
):
    return search_knowledge(
        user_id=user_id,
        keyword=keyword
    )


def remove_knowledge(
    user_id: int,
    knowledge_id: int
):
    return delete_knowledge(
        user_id=user_id,
        knowledge_id=knowledge_id
    )
