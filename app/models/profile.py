from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database.base import Base


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, nullable=True, index=True)

    name = Column(String, nullable=True)

    nickname = Column(String, nullable=True)

    email = Column(String, nullable=True)

    phone = Column(String, nullable=True)

    language = Column(String, default="id")

    timezone = Column(String, default="Asia/Jakarta")

    currency = Column(String, default="IDR")

    created_at = Column(DateTime, default=datetime.utcnow)
