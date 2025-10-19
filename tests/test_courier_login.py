import requests
from urls import Urls
from data import ERROR

class TestCourierLogin:

    def test_login_success(self, courier):
        resp = requests.post(Urls.LOGIN_COURIER, data=courier)
        assert resp.status_code == 200
        assert "id" in resp.json()

    def test_login_missing_password_fails(self):
        data = {"login": "some_login", "password": ""}
        resp = requests.post(Urls.LOGIN_COURIER, data=data)
        assert resp.status_code == 400
        assert resp.json()["message"] == ERROR["LOGIN_NOT_ENOUGH_DATA"]

    def test_login_wrong_credentials_fails(self):
        resp = requests.post(Urls.LOGIN_COURIER, data={
            "login": "nonexist123",
            "password": "123"
        })
        assert resp.status_code == 404
        assert resp.json()["message"] == ERROR["COURIER_ACCOUNT_NOT_FOUND"]