import requests
from urls import Urls

class TestOrdersList:

    def test_get_orders_list_returns_data(self):
        # GET-запрос — без тела
        resp = requests.get(Urls.LIST_ORDERS)
        assert resp.status_code == 200
        data = resp.json()
        assert "orders" in data
        assert "pageInfo" in data