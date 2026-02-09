from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.core.utils import get_obj_or_404
from app.schemas.chat import ChatCreate, ChatRead, ChatWithMessageRead
from app.crud.chat import chat_crud

router = APIRouter(prefix="/chats", tags=["chats"])


@router.get(
    "/{chat_id}/",
    response_model=ChatWithMessageRead,
)
async def get_chat(
    chat_id: int,
    limit: int = Query(20, ge=1, le=100),
    session: AsyncSession = Depends(get_async_session),
):
    chat = await chat_crud.get_with_message(chat_id, session)
    if not chat:
        raise HTTPException(404, "Чат не найден!")
    return chat


@router.post(
    "/",
    response_model=ChatRead
)
async def create_chat(
    chat_in: ChatCreate,
    session: AsyncSession = Depends(get_async_session),
):
    db_chat = await chat_crud.create(chat_in.model_dump(), session)
    return db_chat


@router.delete(
    "/{chat_id}/",
    response_model=ChatRead,
)
async def delete_chat(
        chat_id: int,
        session: AsyncSession = Depends(get_async_session),
):
    chat_obj = await get_obj_or_404(chat_id, chat_crud, session)
    await chat_crud.delete(chat_obj, session)
    return chat_obj
