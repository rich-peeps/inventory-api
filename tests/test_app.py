# tests/test_app.py
import json
from app import app, inventory


def test_get_inventory_item_found():
    client = app.test_client()
    # assume at least one item exists
    item_id = inventory[0]["id"]
    resp = client.get(f"/inventory/{item_id}")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["id"] == item_id


def test_get_inventory_item_not_found():
    client = app.test_client()
    resp = client.get("/inventory/999999")  # unlikely ID
    assert resp.status_code == 404
    data = resp.get_json()
    assert "error" in data


def test_patch_inventory_item_updates_price_and_stock():
    client = app.test_client()

    # create a temp item via POST if needed
    create_resp = client.post(
        "/inventory",
        json={"barcode": "0000000000000", "price": 1.0, "stock": 5},
    )
    assert create_resp.status_code == 201
    created = create_resp.get_json()
    item_id = created["id"]

    # now patch it
    patch_resp = client.patch(
        f"/inventory/{item_id}",
        json={"price": 2.5, "stock": 10},
    )
    assert patch_resp.status_code == 200
    updated = patch_resp.get_json()
    assert updated["price"] == 2.5
    assert updated["stock"] == 10


def test_delete_inventory_item():
    client = app.test_client()

    # create a temp item
    create_resp = client.post(
        "/inventory",
        json={"barcode": "1111111111111", "price": 3.0, "stock": 2},
    )
    assert create_resp.status_code == 201
    created = create_resp.get_json()
    item_id = created["id"]

    # delete it
    del_resp = client.delete(f"/inventory/{item_id}")
    assert del_resp.status_code == 204
    assert del_resp.data == b""  # no content

    # verify it's gone
    get_resp = client.get(f"/inventory/{item_id}")
    assert get_resp.status_code == 404
