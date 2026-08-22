from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database.base import Base


class Schedule(Base):
    __tablename__ = "schedules"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, nullable=False, index=True)

    title = Column(String, nullable=False)

    description = Column(String)

    event_time = Column(DateTime, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
