import json
import os

DATA_FILE = "inventory.json"


def load_inventory():
    if not os.path.exists(DATA_FILE):
        return[]
    
    with open(DATA_FILE, "r") as file:
        return json.load(file)
    
def save_inventory(inventory):
    with open(DATA_FILE, "w") as file:
        json.dump(inventory, file, indent=4)


def add_item(inventory):
    name = input("Item name: ").strip()
    category = input("Category: ").strip()
    quantity = int(input("Quantity: "))
    unit = input("Unit (count, boxes, bottles, lbs, etc.): ").strip()
    minimum = int(input("Minimum quantity before restock: "))

    item = {
        "name": name,
        "category": category,
        "quantity": quantity,
        "unit": unit,
        "minimum": minimum
    }

    inventory.appent(item)
    save_inventory(inventory)
    print(f"{name} added successfully.")

def view_inventory(inventory):
    if not inventory:
        print("No inventory items found.")
        return
    
    print("\nCurrent Inventory")
    print("-" * 40)

    for item in inventory:
        print(
            f"{item['name']} | {item['category']} | "
            f"{item['quantity']} {item['unit']} | Restock at: {item['minimum']}"

        )

def show_shopping_list(inventory):
    shopping_list = [
        item for item in inventory
        if item["quantity"] <= item["minimum"]
    ]

    if not shopping_list:
        print("You do not need to restock anything right now.")
        return

    print("\nShopping List")
    print("-" * 40)

    for item in shopping_list:
        print(
            f"{item['name']} - current: {item['quantity']} {item['unit']}, "
            f"Minimum: {item['minimum']} {item['unit']}"
        )

def update_quantity(inventory):
    name = input("Enter name to update: ").strip().lower()

    for item in inventory:
        if item["name"].lower() == name:
            print(f"Current quantity: {item['quantity']} {item['unit']}")
            item["quantity"] = int(input("New quantity: "))
            save_inventory(inventory)
            print(f"{item['name']} updated seccessfully.")
            return
    
    print("Item not found.")

def main():
    inventory = load_inventory()

    while True:
        print("\nHone Inventory App")
        print("1. Add item")
        print("2. View inventory")
        print("3. Update quantity")
        print("4. Show shopping list")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_item(inventory)
        elif choice == "2":
            view_inventory(inventory)
        elif choice == "3":
            update_quantity(inventory)
        elif choice == "4":
            show_shopping_list(inventory)
        elif choice == "5":
            break
        else:
            print("Invalid option. Try again.")

main()