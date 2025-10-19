import pytest
import requests
from urls import Urls
from data import ORDER_BASE, ORDER_COLORS

class TestOrderCreate:

    @pytest.mark.parametrize("color", ORDER_COLORS)
    def test_create_order_with_color_variants(self, color):
        payload = ORDER_BASE.copy()
        if color is not None:
            payload["color"] = color

        # Для заказов
        resp = requests.post(Urls.CREATE_ORDER, json=payload)
        assert resp.status_code == 201
        assert "track" in resp.json()