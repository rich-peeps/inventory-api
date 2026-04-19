# Inventory Management API (Flask + External API + CLI)

A small inventory management system built with **Flask**, featuring:

- A RESTful JSON API with full **CRUD** for inventory items.
- Integration with the **OpenFoodFacts** public API to enrich products by barcode.
- A simple **CLI** frontend that talks to the Flask API.
- A basic **test suite** using `pytest` and `monkeypatch`.

This project is a summative lab for practicing REST API design, external API consumption, CLI integration, and testing.

---

## Project Structure

```text
inventory-api/
  app.py                   # Flask REST API
  inventory_data.py        # In-memory "database" (list of dicts)
  openfoodfacts_client.py  # Helper client for OpenFoodFacts
  cli.py                   # CLI frontend (interacts with API using requests)
  tests/
    test_app.py
    test_openfoodfacts.py
  tests/conftest.py        # Ensures project root is importable in tests
  README.md
  requirements.txt         # (optional) if you export deps
