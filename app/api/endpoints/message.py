from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.core.utils import get_obj_or_404
from app.schemas.message import MessageCreate, MessageRead
from app.crud.message import message_crud
from app.crud.chat import chat_crud

router = APIRouter(prefix="/chats", tags=["message"])


@router.post(
    "/{chat_id}/messages/",
    response_model=MessageRead
)
async def create_message(
    message_in: MessageCreate,
    chat_id: int,
    session: AsyncSession = Depends(get_async_session),
):
    await get_obj_or_404(chat_id, chat_crud, session)
    db_message = await message_crud.create(
        {**message_in.model_dump(), "chat_id": chat_id},
        session
    )
    return db_message