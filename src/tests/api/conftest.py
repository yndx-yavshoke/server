import pytest
import requests
import string
import random
from datetime import datetime

@pytest.fixture
def api_client():
    base_url = "http://localhost:3000"
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    
    session.base_url = base_url

    def api_request (method, endpoint, **kwargs): 
        url = f"{base_url}{endpoint}"
        return session.request(method, url, **kwargs)
    
    session.api_request = api_request
    yield session
    session.close()

@pytest.fixture
def test_user(api_client):
    
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    email = f"a{random_str}b@gmail.com"

    password_length = random.randint(6, 20)
    password = ''.join(random.choices(
        string.ascii_letters + string.digits,
        k=password_length
    ))

    user_data = {
        "email": email,
        "password": password,
        "age": random.randint(0, 99)
    }
    response = api_client.api_request("POST", "/auth/register", json=user_data)
    assert response.status_code == 200, f"Ошибка регистрации: {response.text}"

    response_data = response.json()
    user_data.update({
        "token": response_data["token"],
        "id": response_data["user"]["id"],
        "name": response_data["user"]["name"]
    })

    yield user_data  
    