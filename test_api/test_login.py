import requests
import random
from test_api.utils.URL import register_url, login_url
from test_api.utils.data_generator import generate_unique_email, generate_random_string

# Успешное залогинивание
def test_login_success():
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

# Залогинивание с неверным паролем
def test_login_wrong_password():
    unique_email = generate_unique_email(prefix="user", domain="gmail.com")
    correct_password = generate_random_string(10)
    wrong_password = generate_random_string(15)  
    
    register_payload = {
        "email": unique_email,
        "password": correct_password,
        "age": random.randint(0, 99)
    }
    register_response = requests.post(register_url, json=register_payload)
    assert register_response.status_code in [200, 201]

    login_response = requests.post(login_url, json={
        "email": unique_email,
        "password": wrong_password  
    })
    assert login_response.status_code == 422