from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime

from app.database.base import Base

from sqlalchemy.orm import relationship

class TelegramUser(Base):
    __tablename__ = "telegram_users"

    id = Column(Integer, primary_key=True)

    telegram_id = Column(String, unique=True, nullable=False)

    username = Column(String)

    first_name = Column(String)

    last_name = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)

    reminders = relationship(
    "Reminder",
    back_populates="user",
    cascade="all, delete-orphan"
)

    conversations = relationship(
    "Conversation",
    back_populates="user",
    cascade="all, delete-orphan",
)

    memories = relationship(
    "Memory",
    back_populates="user",
)