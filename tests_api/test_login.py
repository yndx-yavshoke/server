import pytest
import requests
import uuid
import random
import conftest
    
# Проверка на ШОКовость зарегистрированного пользователя
def test_exist_user_true(base_url, create_user):

    payload2 = {
        "email": create_user.email
    }
    response2 = requests.post(conftest.exist_url(base_url), json=payload2)
    assert response2.status_code == 200

    data = response2.json()
    assert "exist" in data
    assert data["exist"] is True    

# Проверка на ШОКовость при незарегистрированном юзере
def tests_exist_user_false(base_url):
    new_user = conftest.user()
    payload = {
            "email": new_user.email
    }
    response = requests.post(conftest.exist_url(base_url), json=payload)
    assert response.status_code == 200

    data = response.json()
    assert "exist" in data
    assert data["exist"] is False

# Проверка работы ручки health
def test_health_server():
    url = "http://localhost:3000/health"
    response = requests.get(url)
    assert response.status_code == 200

    data = response.json()
    print(data) 

# Работа ручки /user/me
def test_user_me(response_authorization):
    headers = {"Authorization": f"Bearer {response_authorization["token"]}"}

    url = "http://localhost:3000/user/me"
    response = requests.get(url, headers=headers)
    assert response.status_code == 200

    data = response.json()
    print(data)     

# Проверка регистрации нового пользователя
def test_registration_user(base_url):
    new_user = conftest.user()
    response = new_user.create_user(base_url)

    assert "user" in response
    assert response["user"]["email"] == new_user.email
    assert response["user"]["age"] == new_user.age
    assert response["user"]["name"] == "Neko"

# Проверка авторизации пользователя
def test_authorization_user(base_url):
    new_user = conftest.user()
    new_user.create_user(base_url)
    response = new_user.login_user(base_url)

    assert "token" in response
    assert "user" in response
    assert response["user"]["email"] == new_user.email
    assert response["user"]["age"] == new_user.age
    assert response["user"]["name"] == "Neko"    

# Изменение имени
def test_change_username(response_authorization):

    headers = {"Authorization": f"Bearer {response_authorization["token"]}"}
    url = "http://localhost:3000/user/name"
    payload = {
        "name": "Artur"
    }
    response = requests.patch(url, json=payload, headers=headers)
    assert response.status_code == 200

    data = response.json()
    assert "user" in data
    assert data["user"]["name"] == "Artur"