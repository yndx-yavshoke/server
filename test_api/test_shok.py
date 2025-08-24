import requests
import random
from test_api.utils.URL import register_url, exist_url
from test_api.utils.data_generator import generate_unique_email, generate_random_string

# Проверка, что пользователь в ШОКе
def test_exist_user():
    unique_email = generate_unique_email(prefix="user", domain="gmail.com")
    password = generate_random_string(10)
    unique_age = random.randint(0, 99)
    
    register_payload = {
        "email": unique_email,
        "password": password,
        "age": unique_age
    }
    register_response = requests.post(register_url, json=register_payload)
    assert register_response.status_code in [200, 201]

    exist_payload = {
        "email": unique_email
    }
    exist_response = requests.post(exist_url, json=exist_payload)
    assert exist_response.status_code == 200

    data = exist_response.json()
    assert "exist" in data
    assert data["exist"] is True

# Проверка, что пользователь не в ШОКе
def test_not_exist_user():
    non_existent_email = generate_unique_email(prefix="nonexistent", domain="gmail.com")
    
    exist_payload = {
        "email": non_existent_email
    }
    exist_response = requests.post(exist_url, json=exist_payload)
    assert exist_response.status_code == 200

    data = exist_response.json()
    assert "exist" in data
    assert data["exist"] is False