import pytest

@pytest.fixture
def registration_data():
    return {
        "email": "john@example.com",
        "first_name": "John",
        "last_name": "Smith",
        "password": "ExamplePassword123"
    }

def test_new_user(client, registration_data):
    response = client.post("/users", json=registration_data)
    assert response.status_code == 201

    data = response.json()

    assert data["email"] == registration_data["email"]
    assert "password" not in data
    assert "password_hash" not in data

def test_register_duplicate_email(client, registration_data):
    response = client.post("/users", json=registration_data)
    assert response.status_code == 201

    response = client.post("/users", json=registration_data)
    assert response.status_code == 409

def test_register_invalid_email(client, registration_data):
    registration_data["email"] = "NotAnEmail.com"
    response = client.post("/users", json=registration_data)

    assert response.status_code == 422


def test_register_short_password(client, registration_data):
    registration_data["password"] = "www"
    response = client.post("/users", json=registration_data)

    assert registration_data["password"] not in response.text
    assert response.status_code == 422

def test_register_extra_fields(client, registration_data):
    registration_data["extra"] = "www"
    response = client.post("/users", json=registration_data)

    assert response.status_code == 422