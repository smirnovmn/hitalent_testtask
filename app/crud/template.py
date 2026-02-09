from sqlalchemy import select
from app.models import Operator
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

from .base import BaseCRUD


class TemplateCRUD(BaseCRUD):
    async def get_by_name(
        self,
        name: str,
        session: AsyncSession
    ) -> Optional[Operator]:
        result = await session.execute(
            select(self.model).where(self.model.name == name)
        )
        return result.scalars().first()


operator_crud = TemplateCRUD(Operator)
