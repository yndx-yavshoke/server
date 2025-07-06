import pytest
import uuid
import random
import requests

@pytest.fixture
def base_url():
    return "http://localhost:3000"

@pytest.fixture
def create_user(base_url):
    new_user = user()
    new_user.create_user(base_url)
    return new_user

@pytest.fixture
def response_authorization(base_url, create_user):
    new_user = create_user
    response_auth = new_user.login_user(base_url)
    return response_auth

def register_url(base_url):
    return f"{base_url}/auth/register"

def login_url(base_url):
    return f"{base_url}/auth/login"

def exist_url(base_url):
    return f"{base_url}/exist"

def create_user_email():
    unique_email = f"user_{uuid.uuid4().hex[:8]}@mail.ru"
    return unique_email

def create_user_age():
    unique_age = random.randint(0, 99)
    return unique_age

def create_user_password():
    unique_password = uuid.uuid4().hex[:8]
    return unique_password

class user():
    def __init__(self):
        self.email = create_user_email()
        self.age = create_user_age()
        self.password = create_user_password()
        #self.name = "Neko"
        self.payload = {
            "email": self.email,
            "password": self.password,
            "age": self.age
            #"name": self.name
        }

    def create_user(self, base_url):
        response = requests.post(register_url(base_url), json=self.payload)
        if response.status_code not in (200, 201):
            raise ValueError(f"Ошибка регистрации: {response.text}")
        return response.json()
    
    def login_user(self, base_url):
        response = requests.post(login_url(base_url), json=self.payload)
        if response.status_code not in (200, 201):
            raise ValueError(f"Ошибка авторизации: {response.text}")
        return response.json()
