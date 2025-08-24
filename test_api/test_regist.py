import requests
import random
from test_api.utils.URL import register_url
from test_api.utils.data_generator import generate_unique_email, generate_random_string

# Успешная регистрация нового пользователя
def test_regist_success():
    unique_email = generate_unique_email(prefix="", domain="gmail.com")
    password = generate_random_string(10)
    
    register_payload = {
        "email": unique_email,
        "password": password,
        "age": random.randint(0, 99)
    }
    register_response = requests.post(register_url, json=register_payload)
    assert register_response.status_code in [200, 201]

# Попытка повторной регистрации
def test_regist_again():
    unique_email = generate_unique_email(prefix="", domain="gmail.com")
    password = generate_random_string(10)
    
    register_payload = {
        "email": unique_email,
        "password": password,
        "age": random.randint(0, 99)
    }
    register_response = requests.post(register_url, json=register_payload)
    register_response_again = requests.post(register_url, json=register_payload)
    assert register_response_again.status_code in [422, 400]

# Попытка регистрации с длинным email
def test_regist_long_email():

    long_local_part = generate_random_string(300)  
    long_email = f"{long_local_part}@gmail.com"
    password = generate_random_string(10)
    
    register_payload = {
        "email": long_email,
        "password": password,
        "age": random.randint(0, 99)
    }
    register_response = requests.post(register_url, json=register_payload)
    assert register_response.status_code == 422

# Попытка регистрации с email без домена
def test_regist_email_no_domain():
   
    local_part = generate_random_string(10)  
    password = generate_random_string(10)
    
    register_payload = {
        "email": local_part, 
        "password": password,
        "age": random.randint(0, 99)
    }
    register_response = requests.post(register_url, json=register_payload)
    assert register_response.status_code == 422