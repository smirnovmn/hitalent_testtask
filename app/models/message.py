from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from app.core.db import Base
from sqlalchemy.orm import relationship


class Message(Base):
    """Модель для сущности 'Сообщение'."""

    __tablename__ = "message"

    text = Column(String(5000), nullable=False)
    chat_id = Column(Integer, ForeignKey("chat.id", ondelete="CASCADE"))
    chat = relationship("Chat", back_populates="messages")
    created_at = Column(DateTime, default=datetime.utcnow)
