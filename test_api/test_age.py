import requests
import random
from test_api.utils.data_generator import generate_unique_email
from test_api.utils.URL import register_url

# Тестирование граничного значения 0
def test_zero_number():
    unique_email = generate_unique_email()
    register_payload = {
        "email": unique_email,
        "password": "TestPassword123",
        "age": 0
    }
    register_response = requests.post(register_url, json=register_payload)
    assert register_response.status_code == 200

# Тестирование граничного значения 99
def test_ninenine_number():
    unique_email = generate_unique_email()
    register_payload = {
        "email": unique_email,
        "password": "TestPassword123",
        "age": 99
    }
    register_response = requests.post(register_url, json=register_payload)
    assert register_response.status_code == 200   

# Тестирование граничного значения >99
def test_toobig_number():
    unique_email = generate_unique_email()
    register_payload = {
        "email": unique_email,
        "password": "TestPassword123",
        "age": random.randint(100, 200)
    }
    register_response = requests.post(register_url, json=register_payload)
    assert register_response.status_code == 422

# Тестирование отрицательного возраста
def test_negative_number():
    unique_email = generate_unique_email()
    register_payload = {
        "email": unique_email,
        "password": "TestPassword123",
        "age": random.randint(-10, -1)
    }
    register_response = requests.post(register_url, json=register_payload)
    assert register_response.status_code == 422

# Тестирование пустого возраста
def test_null_number():
    unique_email = generate_unique_email()
    register_payload = {
        "email": unique_email,
        "password": "TestPassword123",
        "age": ''
    }
    register_response = requests.post(register_url, json=register_payload)
    assert register_response.status_code == 422