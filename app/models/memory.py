from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database.base import Base


class Memory(Base):
    __tablename__ = "memories"

    id = Column(Integer, primary_key=True, index=True)

    key = Column(String, unique=True, nullable=False)

    value = Column(String, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)