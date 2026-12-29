from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from datetime import datetime

from app.models import User
from app.schemas import UserCreate
from app.security import hash_password


# Get a user email from the database, to see if it exists
def get_user_by_email(db: Session, email: str) -> User | None:
    return db.scalar(select(User).where(User.email == email))

# Create an email
def create_user(db: Session, user: UserCreate) -> User:
    hashed_password = hash_password(user.password.get_secret_value())
    new_user = User(
        email = user.email,
        first_name = user.first_name,
        last_name = user.last_name,
        password_hash = hashed_password,
    )

    db.add(new_user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    db.refresh(new_user)

    return new_user


