def test_get_current_user(api_client, test_user):
    headers = {
        "Authorization": f"Bearer {test_user['token']}",
        "Content-Type": "application/json"
    }
    
    response = api_client.api_request("GET", "/user/me", headers=headers)
    
    assert response.status_code == 200
    response_data = response.json()
    
    assert "user" in response_data
    user = response_data["user"]
  
    assert user["id"] == test_user["id"]
    assert user["email"] == test_user["email"]
    assert user["age"] == test_user["age"]
    assert user["name"] == test_user["name"]

def test_get_user_no_token(api_client, test_user):
    response = api_client.api_request("GET", "/user/me")
    
    assert response.status_code == 401
    response_data = response.json()