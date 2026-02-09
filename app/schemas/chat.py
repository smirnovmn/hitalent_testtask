from datetime import datetime
from typing import List
from pydantic import BaseModel, ConfigDict

from app.schemas.message import MessageRead

class ChatCreate(BaseModel):
    title: str


class ChatWithMessageRead(BaseModel):
    id: int
    title: str
    created_at: datetime
    messages: List[MessageRead]
    
    model_config = ConfigDict(from_attributes=True)


class ChatRead(BaseModel):
    id: int
    title: str
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)