from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from psycopg.errors import UniqueViolation

from app.models import User
from app.schemas import UserCreate
from app.security import hash_password

# Exception for duplicate emails
class EmailAlreadyExistsError(Exception):
    """Raised when an email address is already registered."""

# Get a user email from the database, to see if it exists
def get_user_by_email(db: Session, email: str) -> User | None:
    return db.scalar(select(User).where(User.email == email))

# Create a user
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
    except IntegrityError as error:
        db.rollback()

        if (
            isinstance(error.orig, UniqueViolation)
            and error.orig.diag.constraint_name == "users_email_key"
        ): 
            raise EmailAlreadyExistsError() from error
        raise
    db.refresh(new_user)
    return new_user