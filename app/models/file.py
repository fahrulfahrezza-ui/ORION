from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database.base import Base


class File(Base):
    __tablename__ = "files"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, nullable=True, index=True)

    filename = Column(String, nullable=False)

    filepath = Column(String, nullable=False)

    filetype = Column(String, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
