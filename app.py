from flask import Flask, jsonify, request
from inventory_data import inventory
from openfoodfacts_client import fetch_product_by_barcode

app = Flask(__name__)

# -------- helpers --------

def get_next_id() -> int:
    return max((item["id"] for item in inventory), default=0) + 1

def find_item(item_id: int):
    return next((item for item in inventory if item["id"] == item_id), None)

# -------- routes --------

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Inventory Management API"}), 200


@app.route("/inventory", methods=["GET"])
def get_inventory():
    """
    GET /inventory → Fetch all items
    Optional: ?brand=Silk, ?name=Milk, etc.
    """
    items = inventory

    brand = request.args.get("brand")
    if brand:
        items = [i for i in items if (i.get("brand") or "").lower() == brand.lower()]

    return jsonify(items), 200


@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_inventory_item(item_id):
    """
    GET /inventory/<id> → Fetch single item
    """
    item = find_item(item_id)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item), 200


@app.route("/inventory", methods=["POST"])
def create_inventory_item():
    """
    POST /inventory → Add new item
    Expected JSON at minimum: { "barcode": "...", "price": 3.99, "stock": 10 }
    Optionally calls OpenFoodFacts to populate product details.
    """
    data = request.get_json() or {}
    barcode = data.get("barcode")
    price = data.get("price")
    stock = data.get("stock", 0)

    if not barcode or price is None:
        return jsonify({"error": "barcode and price are required"}), 400

    # fetch external data
    product_info = fetch_product_by_barcode(barcode)

    new_item = {
        "id": get_next_id(),
        "barcode": barcode,
        "price": float(price),
        "stock": int(stock),
        "product_name": data.get("product_name") or product_info.get("product_name"),
        "brand": data.get("brand") or product_info.get("brands"),
        "ingredients": data.get("ingredients") or product_info.get("ingredients_text"),
    }
    inventory.append(new_item)
    return jsonify(new_item), 201


@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_inventory_item(item_id):
    """
    PATCH /inventory/<id> → Update partial fields (e.g., price, stock).
    """
    item = find_item(item_id)
    if not item:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json() or {}

    if "price" in data:
        item["price"] = float(data["price"])
    if "stock" in data:
        item["stock"] = int(data["stock"])
    if "product_name" in data:
        item["product_name"] = data["product_name"]
    if "brand" in data:
        item["brand"] = data["brand"]

    return jsonify(item), 200


@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_inventory_item(item_id):
    """
    DELETE /inventory/<id> → Remove item
    """
    item = find_item(item_id)
    if not item:
        return jsonify({"error": "Item not found"}), 404

    inventory.remove(item)
    return "", 204


if __name__ == "__main__":
    app.run(debug=True, port=5000)
