# tests/test_openfoodfacts.py

import json
from types import SimpleNamespace
import openfoodfacts_client


class FakeResponse:
    def __init__(self, status_code=200, json_data=None):
        self.status_code = status_code
        self._json_data = json_data or {}

    def json(self):
        return self._json_data


def test_fetch_product_success(monkeypatch):
    """
    When OpenFoodFacts returns status 1 and a valid product,
    we should get a normalized dict with product_name, brands, ingredients_text.
    """

    def fake_get(url, timeout=5):
        data = {
            "status": 1,
            "product": {
                "product_name": "Test Product",
                "brands": "TestBrand",
                "ingredients_text": "Water, sugar",
            },
        }
        return FakeResponse(status_code=200, json_data=data)

    monkeypatch.setattr("openfoodfacts_client.requests.get", fake_get)

    result = openfoodfacts_client.fetch_product_by_barcode("1234567890123")
    assert result["product_name"] == "Test Product"
    assert result["brands"] == "TestBrand"
    assert result["ingredients_text"] == "Water, sugar"


def test_fetch_product_not_found(monkeypatch):
    """
    When status != 1, return {}.
    """

    def fake_get(url, timeout=5):
        data = {"status": 0}
        return FakeResponse(status_code=200, json_data=data)

    monkeypatch.setattr("openfoodfacts_client.requests.get", fake_get)

    result = openfoodfacts_client.fetch_product_by_barcode("0000000000000")
    assert result == {}


def test_fetch_product_http_error(monkeypatch):
    """
    When HTTP status is not 200, return {}.
    """

    def fake_get(url, timeout=5):
        return FakeResponse(status_code=500, json_data={})

    monkeypatch.setattr("openfoodfacts_client.requests.get", fake_get)

    result = openfoodfacts_client.fetch_product_by_barcode("123")
    assert result == {}


def test_fetch_product_network_error(monkeypatch):
    """
    When requests.get raises an exception, return {}.
    """

    def fake_get(url, timeout=5):
        raise Exception("Network error")

    monkeypatch.setattr("openfoodfacts_client.requests.get", fake_get)

    result = openfoodfacts_client.fetch_product_by_barcode("123")
    assert result == {}
