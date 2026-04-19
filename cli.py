import requests

BASE_URL = "http://localhost:5000"

def list_items():
    resp = requests.get(f"{BASE_URL}/inventory")
    if resp.status_code != 200:
        print("Error listing inventory:", resp.json())
        return
    for item in resp.json():
        print(f"[{item['id']}] {item.get('product_name') or 'Unknown'} "
              f"- {item.get('brand') or ''} - ${item['price']} (stock: {item['stock']})")

def add_item():
    barcode = input("Barcode: ").strip()
    price = input("Price: ").strip()
    stock = input("Stock (default 0): ").strip() or "0"

    payload = {
        "barcode": barcode,
        "price": float(price),
        "stock": int(stock),
    }

    resp = requests.post(f"{BASE_URL}/inventory", json=payload)
    print("Status:", resp.status_code)
    print("Response:", resp.json())

def update_item():
    item_id = int(input("Item ID to update: "))
    price = input("New price (leave blank to skip): ").strip()
    stock = input("New stock (leave blank to skip): ").strip()

    payload = {}
    if price:
        payload["price"] = float(price)
    if stock:
        payload["stock"] = int(stock)

    resp = requests.patch(f"{BASE_URL}/inventory/{item_id}", json=payload)
    print("Status:", resp.status_code)
    print("Response:", resp.json() if resp.content else "")

def delete_item():
    item_id = int(input("Item ID to delete: "))
    resp = requests.delete(f"{BASE_URL}/inventory/{item_id}")
    print("Status:", resp.status_code)
    if resp.status_code != 204:
        print("Response:", resp.json())

def main():
    while True:
        print("\nInventory CLI")
        print("1. List items")
        print("2. Add item")
        print("3. Update item")
        print("4. Delete item")
        print("5. Quit")
        choice = input("Choice: ").strip()

        if choice == "1":
            list_items()
        elif choice == "2":
            add_item()
        elif choice == "3":
            update_item()
        elif choice == "4":
            delete_item()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
