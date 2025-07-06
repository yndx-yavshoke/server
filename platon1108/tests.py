import pytest
import requests
from conftest import BASE_URL, generate_user, generate_username


def test_auth_valid_user(valid_user):
    response = requests.post(BASE_URL + '/auth/login', json=valid_user['data'])
    assert response.status_code == 200
    user_data = response.json()
    assert user_data['user']['email'] == valid_user['data']['email']
    assert user_data['user']['age'] == valid_user['data']['age']
    assert user_data['user']['id'] == valid_user['id']
    assert user_data['user']['name']
    assert user_data['token']


def test_auth_unregistered_email():
    response = requests.post(BASE_URL + '/auth/login', json=generate_user())
    assert response.status_code == 422
    assert response.json()['fields']['password'] == 'Неправильный логин или пароль'


def test_auth_invalid_password(valid_user):
    response = requests.post(BASE_URL + '/auth/login', json=valid_user['data'] | {'password': 'password'})
    assert response.status_code == 422
    assert response.json()['fields']['password'] == 'Неправильный логин или пароль'

    
def test_auth_invalid_email():
    test_data = generate_user()
    test_data['email'] += '#'
    response = requests.post(BASE_URL + '/auth/login', json=test_data)
    test_data.pop('age')
    assert response.status_code == 422
    assert response.json()['type'] == 'validation'
    assert response.json()['on'] == 'body'
    assert response.json()['found'] == test_data

    
def test_has_exist_registered_user(valid_user):
    response = requests.post(BASE_URL + '/exist', json=valid_user['data'])
    assert response.status_code == 200
    assert response.json()['exist']


def test_has_exist_unregistered_user():
    response = requests.post(BASE_URL + '/exist', json=generate_user())
    assert response.status_code == 200
    assert not response.json()['exist']


def test_change_name_to_valid(token, valid_user):
    name = generate_username(1, 50)
    response = requests.patch(BASE_URL + '/user/name',
                              headers={"Authorization": f"Bearer {token}"},
                              json={"name": name})
    assert response.status_code == 200
    user_data = response.json()
    assert user_data['user']['name'] == name
    assert user_data['user']['email'] == valid_user['data']['email']
    assert user_data['user']['age'] == valid_user['data']['age']
    assert user_data['user']['id'] == valid_user['id']


def test_change_name_unauthorized():
    name = generate_username(1, 50)
    response = requests.patch(BASE_URL + '/user/name',
                              json={"name": generate_username(1, 50)})
    assert response.status_code == 401
    assert response.json()['message'] == 'Authorization header required'


def test_change_name_with_special_uft8_symbols(token, valid_user):
    name = "ИмяName你好！こんにちは！안녕하세요! ✨𝄞😊\∑∫√∞€£¥₹→⇨↻☯⚡♞⚛👍🚀🌍"
    response = requests.patch(BASE_URL + '/user/name',
                              headers={"Authorization": f"Bearer {token}"},
                              json={"name": name})
    assert response.status_code == 200
    user_data = response.json()
    assert user_data['user']['name'] == name
    assert user_data['user']['email'] == valid_user['data']['email']
    assert user_data['user']['age'] == valid_user['data']['age']
    assert user_data['user']['id'] == valid_user['id']
