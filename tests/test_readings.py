import pytest
from fastapi.testclient import TestClient
from app.main import app, readings

client = TestClient(app)

# WHile using a dictionary, clear it between tests
@pytest.fixture(autouse=True)
def reset_readings():
    readings.clear()
    yield
    readings.clear()

# Test cases for the turbidity reading endpoint. Eventually can extend to all readings.
def test_create_turbidity():
    response = client.patch("/readings/2026-01-01", json={"turbidity": 0.3})
    assert response.status_code == 200
    assert response.json() == {"turbidity": 0.3}

# Add a reading to then check it
def test_get_turbidity():
    # Add the reading to read
    response = client.patch("/readings/2026-01-01", json={"turbidity": 0.3})

    # Actual test body
    response = client.get("/readings/2026-01-01")
    assert response.status_code == 200
    assert response.json() == {"turbidity": 0.3}

def test_get_turbidity_by_type():
    # Add the reading to read
    response = client.patch("/readings/2026-01-01", json={"turbidity": 0.3})

    # Actual test body
    response = client.get("/readings/turbidity/2026-01-01")
    assert response.status_code == 200
    assert response.json() == {"turbidity": 0.3}

def test_lower_edge_turbidity():
    response = client.patch("/readings/2026-01-01", json={"turbidity": 0})
    assert response.status_code == 200
    assert response.json() == {"turbidity": 0}

def test_invalid_turbidity():
    response = client.patch("/readings/2026-01-01", json={"turbidity": -1})
    assert response.status_code == 422

def test_change_turbidity():
    # Add the reading to read
    response = client.patch("/readings/2026-01-01", json={"turbidity": 0.3})

    # Change the reading
    response = client.patch("/readings/2026-01-01", json={"turbidity": 0.5})
    assert response.status_code == 200
    assert response.json() == {"turbidity": 0.5}

# General tests for existing/invalid readings
def test_reading_not_found():
    response = client.get("/readings/2026-01-01")
    assert response.status_code == 404

def test_reading_type_not_found():
    # Add the reading to read
    response = client.patch("/readings/2026-01-01", json={"turbidity": 0.3})

    # Actual test body
    response = client.get("/readings/chlorine_free/2026-01-01")
    assert response.status_code == 404

# Tests for patch functionality
def test_patch_no_readings():
    response = client.patch("/readings/2026-01-01", json={})
    assert response.status_code == 422

def test_patch_clear_reading():
    # Add the reading to read
    response = client.patch("/readings/2026-01-01", json={"turbidity": 0.3})

    # Clear the reading
    response = client.patch("/readings/2026-01-01", json={"turbidity": None})
    assert response.status_code == 204

def test_patch_clear_reading_no_existing():
    response = client.patch("/readings/2026-01-01", json={"turbidity": None})
    assert response.status_code == 422

def test_delete_reading():
    # Add the reading to read
    response = client.patch("/readings/2026-01-01", json={"turbidity": 0.3})

    # Delete the reading
    response = client.delete("/readings/2026-01-01")
    assert response.status_code == 204

