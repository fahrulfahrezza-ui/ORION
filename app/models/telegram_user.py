from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime

from app.database.base import Base


class TelegramUser(Base):
    __tablename__ = "telegram_users"

    id = Column(Integer, primary_key=True)

    telegram_id = Column(String, unique=True, nullable=False)

    username = Column(String)

    first_name = Column(String)

    last_name = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)