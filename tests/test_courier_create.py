import pytest
import requests
from urls import Urls
from helpers import generate_random_string
from data import COURIER_BASE, ERROR

class TestCourierCreate:

    def test_create_courier_success(self):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            **COURIER_BASE
        }
        resp = requests.post(Urls.CREATE_COURIER, data=payload)
        assert resp.status_code == 201
        assert resp.json() == {"ok": True}

    def test_create_duplicate_login_fails(self):
        login = generate_random_string()
        p1 = {"login": login, "password": "123", **COURIER_BASE}
        p2 = {"login": login, "password": "456", "firstName": "Other"}

        requests.post(Urls.CREATE_COURIER, data=p1)
        resp = requests.post(Urls.CREATE_COURIER, data=p2)

        assert resp.status_code == 409
        assert resp.json()["message"] == ERROR["DUPLICATE_LOGIN"]

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_missing_field_fails(self, missing_field):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            **COURIER_BASE
        }
        payload.pop(missing_field)

        resp = requests.post(Urls.CREATE_COURIER, data=payload)
        assert resp.status_code == 400
        assert resp.json()["message"] == ERROR["CREATE_NOT_ENOUGH_DATA"]