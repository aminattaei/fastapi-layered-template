from sqlalchemy.orm import Session

from app.data.models.user import User
from app.data.repositories.user import UserRepository
from app.model.user import UserCreate
from app.service.exceptions import UserAlreadyExistsError, UserNotFoundError


def create_user(session: Session, payload: UserCreate) -> User:
    repository = UserRepository(session)
    if repository.get_by_username(payload.username):
        raise UserAlreadyExistsError("Username already exists")
    if repository.get_by_email(str(payload.email)):
        raise UserAlreadyExistsError("Email already exists")
    return repository.add(User(username=payload.username, email=str(payload.email)))


def get_user(session: Session, user_id: int) -> User:
    user = UserRepository(session).get(user_id)
    if user is None:
        raise UserNotFoundError("User not found")
    return user


def list_users(session: Session) -> list[User]:
    return UserRepository(session).list()
