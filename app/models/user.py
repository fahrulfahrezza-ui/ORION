from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from app.database.base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    nickname = Column(String)

    whatsapp = Column(String, unique=True)

    email = Column(String)

    language = Column(String, default="id")

    timezone = Column(String, default="Asia/Jakarta")

    currency = Column(String, default="IDR")

    balance = Column(Float, default=0)

    created_at = Column(DateTime, default=datetime.utcnow)