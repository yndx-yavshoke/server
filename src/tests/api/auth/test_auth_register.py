from datetime import datetime

def test_register_success(api_client, test_user):
    assert test_user["id"] is not None
    assert test_user["token"] is not None

    headers = {"Authorization": f"Bearer {test_user['token']}"}

    response = api_client.api_request(
        "GET",
        "/user/me",
        headers=headers
    )

    response_data = response.json()
    assert response.status_code == 200
    assert "user" in response_data
    user = response_data["user"]
    assert user["email"] == test_user["email"]
    assert user["age"] == test_user["age"]
    assert user.get("name") == "Neko"

def test_register_age_fail(api_client):
    timestamp = datetime.now().strftime("%m%d%H%M%S%f") 
    user_data = {
        "email": f"test_{timestamp}@example.com",
        "password": "TestPassword123",
        "age": 120
    }
    response = api_client.api_request("POST", "/auth/register", json=user_data)

    response_data = response.json()
    assert response.status_code == 422

def test_register_long_email_fail(api_client):
    timestamp = datetime.now().strftime("%m%d%H%M%S%f") 
    user_data = {
        "email": f"test_1234567890{timestamp}1234567890123456789012345678901234567890@example.com",
        "password": "TestPassword123",
        "age": 68
    }
    response = api_client.api_request("POST", "/auth/register", json=user_data)

    response_data = response.json()
    assert response.status_code == 422