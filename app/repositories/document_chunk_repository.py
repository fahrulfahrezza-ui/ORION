from app.database.database import SessionLocal
from app.models.document_chunk import DocumentChunk


def create_chunk(
    knowledge_id,
    chunk_index,
    content,
    embedding
):

    db = SessionLocal()

    chunk = DocumentChunk(
        knowledge_id=knowledge_id,
        chunk_index=chunk_index,
        content=content,
        embedding=embedding
    )

    db.add(chunk)
    db.commit()
    db.refresh(chunk)
    db.close()

    return chunk


def get_chunks_by_knowledge(
    knowledge_id
):

    db = SessionLocal()

    chunks = (
        db.query(DocumentChunk)
        .filter(
            DocumentChunk.knowledge_id == knowledge_id
        )
        .all()
    )

    db.close()

    return chunks