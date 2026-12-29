import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.main import app
from app.database import engine, get_db

from alembic import command
from alembic.config import Config



# Apply migrations to the test database before running tests
@pytest.fixture(scope="session")
def test_engine():
    test_engine = create_engine(
        engine.url.set(database="waterplant_test")
    )

    # Update the database creation logic to use Alembic instead of directly creating the table
    config = Config("alembic.ini")
    config.attributes["engine"] = test_engine
    command.upgrade(config, "head")

    yield test_engine

    test_engine.dispose()

@pytest.fixture
def db_session(test_engine):
    with test_engine.connect() as connection:
        transaction = connection.begin()

        try:
            with Session(
                bind=connection,
                join_transaction_mode="create_savepoint"
            ) as db:
                yield db
        finally:
            transaction.rollback()
        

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

# Fixture for creating an organization
@pytest.fixture
def organization_id(client):
    response = client.post("/organizations", json={"name": "Test Organization"})
    
    assert response.status_code == 201
    return response.json()["id"]

# fixture for creating a plant
@pytest.fixture
def plant_id(client, organization_id):
    response = client.post("/plants", json={"name": "Test Plant", "organization_id": organization_id})
    
    assert response.status_code == 201
    return response.json()["id"]