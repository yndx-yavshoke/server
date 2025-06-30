def test_update_user_name(api_client, test_user):
    new_name = "NewTestName"
    payload = {
        "name": new_name
    }

    headers = {
        "Authorization": f"Bearer {test_user['token']}",
        "Content-Type": "application/json",
        "accept": "application/json"
    }
    
    response = api_client.api_request("PATCH", "/user/name", json=payload, headers=headers)
    
    assert response.status_code == 200    
    response_data = response.json()
    
    assert "user" in response_data
    assert response_data["user"]["name"] == new_name

def test_update_user_long_name(api_client, test_user):
    new_name = "LoNgUsErNaMeWiThExAcTlYSiXtYcHaRaCtErS12345678901234567890123456"
    payload = {
        "name": new_name
    }

    headers = {
        "Authorization": f"Bearer {test_user['token']}",
        "Content-Type": "application/json",
        "accept": "application/json"
    }
    
    response = api_client.api_request("PATCH", "/user/name", json=payload, headers=headers)
    
    assert response.status_code == 422