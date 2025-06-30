def test_exist_false(api_client):
    payload = {"email": "user@example.com"}
    response = api_client.api_request("POST", "/exist", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert "exist" in data
    assert data["exist"] is False

def test_exist_true(api_client, test_user):
    payload = {"email": test_user["email"]}
    response = api_client.api_request("POST", "/exist", json=payload)

    assert response.status_code == 200    
    data = response.json()
    assert "exist" in data
    assert data["exist"] is True