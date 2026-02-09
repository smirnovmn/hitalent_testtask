from datetime import datetime
from sqlalchemy import Column, DateTime, String
from app.core.db import Base
from sqlalchemy.orm import relationship


class Chat(Base):
    """Модель для сущности 'Чат'."""

    __tablename__ = "chat"

    title = Column(String(200), nullable=False)
    messages = relationship("Message", back_populates="chat")
    created_at = Column(DateTime, default=datetime.utcnow)
