from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class DocumentChunk(Base):

    __tablename__ = "document_chunks"

    id = Column(Integer, primary_key=True)

    knowledge_id = Column(
        Integer,
        ForeignKey("knowledge.id"),
    )

    chunk_index = Column(Integer)

    content = Column(Text)

    embedding = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    knowledge = relationship(
        "Knowledge",
        back_populates="chunks",
    )