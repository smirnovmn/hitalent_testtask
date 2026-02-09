from typing import Any
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession


async def get_obj_or_404(
    obj_id: int,
    crud: Any,
    session: AsyncSession
):
    obj = await crud.get(obj_id, session)
    if obj is None:
        raise HTTPException(
            status_code=404,
            detail='Объект с данным id не найден'
        )
    return obj
