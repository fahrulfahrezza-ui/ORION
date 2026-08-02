from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class Reminder(Base):
    __tablename__ = "reminders"

    id = Column(Integer, primary_key=True, index=True)

    # ==========================
    # Owner
    # ==========================
    user_id = Column(
        Integer,
        ForeignKey("telegram_users.id"),
        nullable=False,
    )

    # ==========================
    # Reminder
    # ==========================
    title = Column(String, nullable=False)

    description = Column(String, nullable=True)

    remind_at = Column(DateTime, nullable=False)

    status = Column(String, default="pending")

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    # ==========================
    # Relationship
    # ==========================
    user = relationship(
        "TelegramUser",
        back_populates="reminders"
    )