from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.model.user import UserCreate, UserRead
from app.service.exceptions import UserAlreadyExistsError, UserNotFoundError
from app.service.user import create_user, get_user, list_users

router = APIRouter()
DbSession = Annotated[Session, Depends(get_db)]


@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user_endpoint(payload: UserCreate, session: DbSession) -> UserRead:
    try:
        return create_user(session, payload)
    except UserAlreadyExistsError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc


@router.get("/", response_model=list[UserRead])
def list_users_endpoint(session: DbSession) -> list[UserRead]:
    return list_users(session)


@router.get("/{user_id}", response_model=UserRead)
def get_user_endpoint(user_id: int, session: DbSession) -> UserRead:
    try:
        return get_user(session, user_id)
    except UserNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
