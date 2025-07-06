import pytest
import requests
import uuid
BASE_URL = "https://api.yavshok.ru"


# Проверка доступности API перед запуском тестов
def test_api_healthcheck():
    """Проверка доступности API"""
    response = requests.get(
        f"{BASE_URL}/health",
        headers={"Content-Type": "application/json"},
        timeout=5
    )
    assert response.status_code == 200, f"API недоступно. Код: {response.status_code}"


@pytest.fixture
def test_user():
    """Фикстура с гарантированно уникальным пользователем"""
    unique_id = uuid.uuid4().hex[:8]  # Первые 8 символов UUID
    return {
        "email": f"autotest_{unique_id}@example.com",
        "password": f"Pass{unique_id}!",
        "name": "Test User",
        "age": 25
    }


@pytest.fixture
def registered_user(test_user):
    """Регистрация пользователя с проверкой конфликтов"""
    headers = {"Content-Type": "application/json"}

    # Пытаемся зарегистрировать
    response = requests.post(
        f"{BASE_URL}/auth/register",
        json=test_user,
        headers=headers
    )

    # Если пользователь уже существует - просто логинимся
    if response.status_code == 422 and "уже существует" in response.text:
        login_response = requests.post(
            f"{BASE_URL}/auth/login",
            json={
                "email": test_user["email"],
                "password": test_user["password"]
            },
            headers=headers
        )
        assert login_response.status_code == 200
        return login_response.json()

    assert response.status_code == 200
    return response.json()

@pytest.fixture
def auth_token(registered_user, test_user):
    headers = {"Content-Type": "application/json"}
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={
            "email": registered_user["user"]["email"],
            "password": test_user["password"]
        },
        headers=headers
    )
    print(f"\n[LOGIN DEBUG] Email: {registered_user['user']['email']}")
    print(f"[LOGIN DEBUG] Response: {response.status_code} {response.text}")
    assert response.status_code == 200, "Логин должен быть успешным"
    return response.json()["token"]


def test_check_user_existence(registered_user):
    """Проверка существования пользователя"""
    headers = {"Content-Type": "application/json"}

    # Проверка существующего пользователя
    response = requests.post(
        f"{BASE_URL}/exist",
        json={"email": registered_user["user"]["email"]},
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["exist"] is True, "Пользователь должен существовать"

    # Проверка несуществующего пользователя
    response = requests.post(
        f"{BASE_URL}/exist",
        json={"email": "nonexistentsuperpuper@example.com"},
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["exist"] is False, "Пользователь не должен существовать"


def test_successful_login(registered_user, test_user):
    """Проверка успешной авторизации"""
    headers = {"Content-Type": "application/json"}
    login_data = {
        "email": registered_user["user"]["email"],
        "password": test_user["password"]  # Берём оригинальный пароль из фикстуры
    }

    print(f"\n[DEBUG] Пытаемся войти с данными:", login_data)
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json=login_data,
        headers=headers
    )

    print(f"[DEBUG] Ответ сервера:", response.status_code, response.text)

    assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
    assert "token" in response.json(), "В ответе отсутствует токен"
    assert response.json()["user"]["email"] == test_user["email"], "Email не совпадает"


def test_failed_login(registered_user):
    """Проверка неудачной авторизации"""
    headers = {"Content-Type": "application/json"}
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={
            "email": registered_user["user"]["email"],
            "password": "wrongsuperpuperpassword"
        },
        headers=headers
    )
    assert response.status_code == 422, "Ожидалась ошибка валидации"
    assert "fields" in response.json(), "В ответе должны быть поля ошибок"


def test_update_user_name(auth_token, registered_user):
    """Проверка изменения имени пользователя"""
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {auth_token}"
    }
    new_name = "Updated Super Puper Name"

    # Изменение имени
    response = requests.patch(
        f"{BASE_URL}/user/name",
        json={"name": new_name},
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["user"]["name"] == new_name

    # Проверка изменения
    response = requests.get(
        f"{BASE_URL}/user/me",
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["user"]["name"] == new_name