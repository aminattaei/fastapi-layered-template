from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.data.models.user import User
from app.data.repositories.user import UserRepository
from app.model.user import UserCreate


def create_user(session: Session, payload: UserCreate) -> User:
    repository = UserRepository(session)
    if repository.get_by_username(payload.username):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already exists")
    if repository.get_by_email(str(payload.email)):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")
    return repository.add(User(username=payload.username, email=str(payload.email)))


def get_user(session: Session, user_id: int) -> User:
    user = UserRepository(session).get(user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


def list_users(session: Session) -> list[User]:
    return UserRepository(session).list()
