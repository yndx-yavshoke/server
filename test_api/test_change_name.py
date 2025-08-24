import requests
import random
from test_api.utils.data_generator import generate_unique_email, generate_random_string
from test_api.utils.URL import register_url, login_url, name_url

# Успешная смена имени
def test_change_user_name_success():

    unique_email = generate_unique_email(prefix="user", domain="gmail.com")
    password = generate_random_string(10)  
    
    register_payload = {
        "email": unique_email,
        "password": password,
        "age": random.randint(0, 99)
    }
    register_response = requests.post(register_url, json=register_payload)
    assert register_response.status_code in [200, 201]

    login_response = requests.post(login_url, json={
        "email": unique_email,
        "password": password
    })
    assert login_response.status_code == 200

    token = login_response.json().get("token")

    new_name = {"name": "paupau"}
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.patch(name_url, json=new_name, headers=headers)
    
    assert response.status_code == 200