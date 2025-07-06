import pytest
import requests
from string import digits, ascii_letters, punctuation
from random import choices, randint

BASE_URL = 'http://localhost:3000'

@pytest.fixture()
def valid_user():
    return {'data': user, 'id': id_}


def generate_user():
    return {"email": "".join(choices(ascii_letters + digits, k=randint(1, 40))) + '@yandex.ru',
            "password": "".join(choices(ascii_letters + digits + punctuation, k=randint(5, 20))),
            "age": randint(0, 99)
            }

def generate_username(minlen, maxlen):
    return "".join(choices(ascii_letters + digits, k=randint(1, 50)))

@pytest.fixture()
def token(valid_user):
    try:
        response = requests.post(BASE_URL + '/auth/login', json=valid_user['data'])
        return response.json()['token']
    except Exception as e:
        pytest.fail(f'Authorization failed: {e}')
 
def pytest_sessionstart():
    global user, id_
    try:
        response = requests.get(BASE_URL + '/health')
    except Exception as e:
        pytest.fail(f'Server unavaliable: {e}')
    if response.status_code != 200:
        pytest.fail(f'GET /health returned not OK ({response.status_code}) code')
    
    # Register valid user
    user = generate_user()
    response = requests.post(BASE_URL + '/auth/register', json=user)
    if response.status_code != 200:
        pytest.fail(f'Failed to resigter test user ({user}) with ({response.status_code}) status code ')
    id_ = response.json()['user']['id']
    
