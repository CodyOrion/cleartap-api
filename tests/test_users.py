import pytest
from sqlalchemy.exc import IntegrityError
from app.schemas import UserCreate
from app.users import create_user, get_user_by_email
from app.security import verify_password

@pytest.fixture
def user_data():
    user = UserCreate(
        email="john@example.com",
        first_name="John",
        last_name="Smith",
        password="ExamplePassword123"
    )
    return user


def test_create_user(db_session, user_data):
    created_user = create_user(db_session, user_data)

    assert created_user.id is not None
    assert created_user.email == user_data.email
    assert created_user.first_name == user_data.first_name
    assert created_user.last_name == user_data.last_name
    assert created_user.is_active
    assert created_user.password_hash != user_data.password.get_secret_value()
    assert created_user.created_at is not None
    assert created_user.updated_at is not None
    assert verify_password(user_data.password.get_secret_value(), created_user.password_hash)

def test_user_by_email(db_session, user_data):
    created_user = create_user(db_session, user_data)
    retrieved_user = get_user_by_email(db_session, user_data.email)

    assert retrieved_user is not None
    assert created_user.id == retrieved_user.id

def test_user_by_email_not_found(db_session):
    assert get_user_by_email(db_session, "john@example.com") is None

def test_duplicate_user_email(db_session, user_data):
    create_user(db_session, user_data)

    with pytest.raises(IntegrityError):
        create_user(db_session, user_data)
    existing_user = get_user_by_email(db_session, user_data.email)

    assert existing_user is not None