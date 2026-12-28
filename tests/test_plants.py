## Tests for plant creation, and retrieval
def test_create_plant(client, organization_id):
    response = client.post("/plants", json={"name": "Test Plant", "organization_id": organization_id})

    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["organization_id"] == organization_id

def test_get_plant(client, plant_id):
    response = client.get(f"/plants/{plant_id}")

    assert response.status_code == 200, response.text
    assert response.json()["id"] == plant_id

def test_plant_not_found(client):
    response = client.get("/plants/00000000-0000-0000-0000-000000000000")

    assert response.status_code == 404

def test_create_plant_without_organization(client):
    response = client.post("/plants", json={"name": "Test Plant"})

    assert response.status_code == 422

def test_create_plant_invalid_organization(client):
    response = client.post("/plants", json={"name": "Test Plant", "organization_id": "00000000-0000-0000-0000-000000000000"})

    assert response.status_code == 404