import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product"


def fetch_product_by_barcode(barcode: str) -> dict:
    """
    Fetch product details from OpenFoodFacts by barcode.

    Returns a small, normalized dict like:
    {
        "product_name": "...",
        "brands": "...",
        "ingredients_text": "..."
    }

    or {} if:
      - the product is not found
      - the request fails
      - the response is invalid
    """
    if not barcode:
        return {}

    url = f"{BASE_URL}/{barcode}.json"

    try:
        resp = requests.get(url, timeout=5)
    except Exception:
        # Network error, timeout, DNS issues, etc.
        return {}

    if resp.status_code != 200:
        return {}

    try:
        data = resp.json()
    except ValueError:
        # Not valid JSON
        return {}

    # OpenFoodFacts uses "status": 1 for found, 0 for not found
    if data.get("status") != 1:
        return {}

    product = data.get("product") or {}

    return {
        "product_name": product.get("product_name"),
        "brands": product.get("brands"),
        "ingredients_text": product.get("ingredients_text"),
    }
