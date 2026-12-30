from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.schemas import UserResponse, UserCreate
from app.users import EmailAlreadyExistsError, create_user

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("", status_code=201, response_model=UserResponse)
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    try:
        return create_user(db, user)
    except EmailAlreadyExistsError as error:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        ) from error
    