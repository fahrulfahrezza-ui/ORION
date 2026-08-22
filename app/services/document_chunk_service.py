from app.repositories.document_chunk_repository import (
    create_chunk
)


def add_chunk(
    knowledge_id,
    chunk_index,
    content,
    embedding
):

    return create_chunk(
        knowledge_id=knowledge_id,
        chunk_index=chunk_index,
        content=content,
        embedding=embedding
    )