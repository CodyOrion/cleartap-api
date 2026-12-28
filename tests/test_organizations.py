## Tests for organization creation, and retrieval
def test_create_organization(client):
    response = client.post("/organizations", json={"name": "Test Organization"})

    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["name"] == "Test Organization"

def test_get_organization(client, organization_id):
    response = client.get(f"/organizations/{organization_id}")

    assert response.status_code == 200, response.text
    assert response.json()["id"] == organization_id

def test_organization_not_found(client):
    response = client.get("/organizations/00000000-0000-0000-0000-000000000000")

    assert response.status_code == 404
    assert response.json()["detail"] == "Organization not found"