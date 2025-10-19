import pytest
import requests
from urls import Urls
from helpers import generate_random_string
from data import COURIER_BASE

@pytest.fixture
def courier():
    # Генерируем уникального курьера
    courier_data = {
        "login": generate_random_string(),
        "password": generate_random_string(),
        **COURIER_BASE
    }

    # Создаём курьера
    response = requests.post(Urls.CREATE_COURIER, data=courier_data)
    assert response.status_code == 201, f"Failed to create courier: {response.text}"
    yield courier_data

    # Удаляем курьера после теста
    login_resp = requests.post(Urls.LOGIN_COURIER, data={
        "login": courier_data["login"],
        "password": courier_data["password"]
    })
    if login_resp.status_code == 200 and "id" in login_resp.json():
        courier_id = login_resp.json()["id"]
        requests.delete(f"{Urls.BASE}/courier/{courier_id}")