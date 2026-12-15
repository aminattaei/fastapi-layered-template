def test_create_and_list_users(client):
    response = client.post("/api/users/", json={"username": "amin", "email": "amin@example.com"})
    assert response.status_code == 201
    assert response.json()["username"] == "amin"
    list_response = client.get("/api/users/")
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1
