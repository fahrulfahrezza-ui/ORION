from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./orion.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# import Base
from app.database.base import Base

# import semua model
from app.models.user import User
from app.models.memory import Memory
from app.models.finance import Finance
from app.models.profile import Profile
from app.models.schedule import Schedule
from app.models.reminder import Reminder
from app.models.note import Note
from app.models.knowledge import Knowledge
from app.models.file import File
from app.models.telegram_user import TelegramUser
from app.models.conversation import Conversation

Base.metadata.create_all(bind=engine)