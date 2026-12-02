import pytest
from fastapi.testclient import TestClient
from app.main import app, plants, readings

client = TestClient(app)

# WHile using a dictionary, clear it between tests
@pytest.fixture(autouse=True)
def reset_readings():
    plants.clear()
    readings.clear()
    yield
    plants.clear()
    readings.clear()


@pytest.fixture
def plant_id():
    response = client.post("/plants", json={"name": "Test Plant"})
    assert response.status_code == 201
    return response.json()["id"]


def reading_path(plant_id: str) -> str:
    return f"/plants/{plant_id}/readings/2026-01-01"


# Test cases for the turbidity reading endpoint. Eventually can extend to all readings.
def test_create_turbidity(plant_id):
    response = client.patch(reading_path(plant_id), json={"turbidity": 0.3})
    assert response.status_code == 201
    assert response.json() == {"turbidity": 0.3}

# Add a reading to then check it
def test_get_turbidity(plant_id):
    # Add the reading to read
    response = client.patch(reading_path(plant_id), json={"turbidity": 0.3})

    # Actual test body
    response = client.get(reading_path(plant_id))
    assert response.status_code == 200
    assert response.json() == {"turbidity": 0.3}

def test_get_turbidity_by_type(plant_id):
    # Add the reading to read
    response = client.patch(reading_path(plant_id), json={"turbidity": 0.3})

    # Actual test body
    response = client.get(f"/plants/{plant_id}/readings/turbidity/2026-01-01")
    assert response.status_code == 200
    assert response.json() == {"turbidity": 0.3}

def test_lower_edge_turbidity(plant_id):
    response = client.patch(reading_path(plant_id), json={"turbidity": 0})
    assert response.status_code == 201
    assert response.json() == {"turbidity": 0}

def test_invalid_turbidity(plant_id):
    response = client.patch(reading_path(plant_id), json={"turbidity": -1})
    assert response.status_code == 422

def test_change_turbidity(plant_id):
    # Add the reading to read
    response = client.patch(reading_path(plant_id), json={"turbidity": 0.3})

    # Change the reading
    response = client.patch(reading_path(plant_id), json={"turbidity": 0.5})
    assert response.status_code == 200
    assert response.json() == {"turbidity": 0.5}

# General tests for existing/invalid readings
def test_reading_not_found(plant_id):
    response = client.get(reading_path(plant_id))
    assert response.status_code == 404

def test_reading_type_not_found(plant_id):
    # Add the reading to read
    response = client.patch(reading_path(plant_id), json={"turbidity": 0.3})

    # Actual test body
    response = client.get(
        f"/plants/{plant_id}/readings/chlorine_free/2026-01-01"
    )
    assert response.status_code == 404

# Tests for patch functionality
def test_patch_no_readings(plant_id):
    response = client.patch(reading_path(plant_id), json={})
    assert response.status_code == 422

def test_patch_clear_reading(plant_id):
    # Add the reading to read
    response = client.patch(reading_path(plant_id), json={"turbidity": 0.3})

    # Clear the reading
    response = client.patch(reading_path(plant_id), json={"turbidity": None})
    assert response.status_code == 204

def test_patch_clear_reading_no_existing(plant_id):
    response = client.patch(reading_path(plant_id), json={"turbidity": None})
    assert response.status_code == 422

def test_delete_reading(plant_id):
    # Add the reading to read
    response = client.patch(reading_path(plant_id), json={"turbidity": 0.3})

    # Delete the reading
    response = client.delete(reading_path(plant_id))
    assert response.status_code == 204