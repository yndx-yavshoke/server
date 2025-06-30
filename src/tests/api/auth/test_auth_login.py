def test_login_success(api_client, test_user):
    user_data = {
        "email": test_user["email"],
        "password": test_user["password"]
    }
    response = api_client.api_request("POST", "/auth/login", json=user_data)

    assert response.status_code == 200
    assert "token" in response.json()
    assert len(response.json()["token"]) > 50

def test_login_fail(api_client):
    user_data = {
        "email": "this_email@example.com",
        "password": "password"
    }
    response = api_client.api_request("POST", "/auth/login", json=user_data)
    assert response.status_code == 422