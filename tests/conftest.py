import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.main import app
from app.database import engine, get_db
from app.models import Base


# Fixture that points to test database for entire session. Creates the database and drops it after.
@pytest.fixture(scope="session")
def test_engine():
    test_engine = create_engine(
        engine.url.set(database="waterplant_test")
    )

    Base.metadata.create_all(test_engine)

    yield test_engine

    test_engine.dispose()

# Runs once per test function. Creates a transaction and rolls it back after the test. 
@pytest.fixture
def client(test_engine):
    with test_engine.connect() as connection:
        transaction = connection.begin()

        def override_get_db():
            with Session(
                bind=connection,
                join_transaction_mode="create_savepoint"
            ) as db:
                yield db

        app.dependency_overrides[get_db] = override_get_db

        try:
            with TestClient(app) as client:
                yield client
        finally:
            app.dependency_overrides.pop(get_db, None)
            transaction.rollback()