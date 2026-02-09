from app.models import Chat
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from .base import BaseCRUD


class ChatCRUD(BaseCRUD):

    async def get_with_message(
        self,
        chat_id: int,
        session: AsyncSession
    ) -> Optional[Chat]:
        stmt = select(self.model).options(
            selectinload(self.model.messages)
        ).where(self.model.id == chat_id)
        result = await session.execute(stmt)
        chat = result.scalar_one_or_none()
        return chat


chat_crud = ChatCRUD(Chat)
