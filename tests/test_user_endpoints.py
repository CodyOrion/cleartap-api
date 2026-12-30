import pytest

@pytest.fixture
def registration_data():
    return {
        "email": "john@example.com",
        "first_name": "John",
        "last_name": "Smith",
        "password": "ExamplePassword123"
    }

def test_new_user(client, registration_data))
    response = client.post("/users", json=registration_data)
    assert response.status_code == 201

    data = response.json()

    assert data["email"] == registration_data["email"]
    assert "password" not in data
    assert "password_hash" not in data