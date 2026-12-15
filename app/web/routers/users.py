from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.model.user import UserCreate, UserRead
from app.service.user import create_user, get_user, list_users

router = APIRouter()
DbSession = Annotated[Session, Depends(get_db)]


@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user_endpoint(payload: UserCreate, session: DbSession) -> UserRead:
    return create_user(session, payload)


@router.get("/", response_model=list[UserRead])
def list_users_endpoint(session: DbSession) -> list[UserRead]:
    return list_users(session)


@router.get("/{user_id}", response_model=UserRead)
def get_user_endpoint(user_id: int, session: DbSession) -> UserRead:
    return get_user(session, user_id)
