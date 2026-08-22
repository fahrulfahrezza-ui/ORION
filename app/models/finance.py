from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from app.database.base import Base


class Finance(Base):
    __tablename__ = "finances"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, nullable=True, index=True)

    # expense / income
    type = Column(String, nullable=False)

    # jumlah uang
    amount = Column(Float, nullable=False)

    # Makanan, Transport, Gaji, dll
    category = Column(String, nullable=False)

    # Deskripsi transaksi
    description = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
