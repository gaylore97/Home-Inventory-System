import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("inventory.json")
SHOPPING_FILE = Path(__file__).with_name("shopping_list.json")

def load_inventory():
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            inventory = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise SystemExit(
            f"{DATA_FILE} contains invalid JSON "
            f"(line {error.lineno}, column {error.colno}). "
            "Fix the file or restore a backup before running the program again."
        )
    except OSError as error:
        raise SystemExit(f"Could not read {DATA_FILE}: {error}")

    if not isinstance(inventory, list):
        raise SystemExit(f"{DATA_FILE} should contain a JSON list.")

    return inventory


    
def save_inventory(inventory):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(inventory, file, indent=4)

def load_shopping_list():
    try:
        with SHOPPING_FILE.open("r", encoding="utf-8") as file:
            shopping_list = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise SystemExit(
            f"{SHOPPING_FILE} contains invalid JSON "
            f"(line {error.lineno}, column {error.colno}). "
            "Fix the file or restore a backup before running the program again."
        )
    except OSError as error:
        raise SystemExit(f"Could not read {SHOPPING_FILE}: {error}")

    if not isinstance(shopping_list, list) or not all(
        isinstance(item, str) for item in shopping_list
    ):
        raise SystemExit(f"{SHOPPING_FILE} should contain a JSON list of item names.")

    return shopping_list


def save_shopping_list(shopping_list):
    with SHOPPING_FILE.open("w", encoding="utf-8") as file:
        json.dump(shopping_list, file, indent=4)



def add_item(inventory):
    name = input("Item name: ").strip()
    category = input("Category: ").strip()
    while True:
        try:
            quantity = int(input("Quantity: "))
            if quantity < 0:
                print("Quantity cannot be negative. Please enter a valid number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    unit = input("Unit (count, boxes, bottles, lbs, etc.): ").strip()
    while True:
        try:
            minimum = int(input("Minimum quantity before restock: "))
            if minimum < 0:
                print("Minimum quantity cannot be negative. Please enter a valid number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    item = {
        "name": name,
        "category": category,
        "quantity": quantity,
        "unit": unit,
        "minimum": minimum
    }

    inventory.append(item)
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

def show_shopping_list(shopping_list):
    if not shopping_list:
        print("The shopping list is currently empty.")
        return

    print("\nShopping List")
    print("-" * 40)

    for item in shopping_list:
        print(item)


def update_quantity(inventory):
    name = input("Enter name to update: ").strip().lower()

    for item in inventory:
        if item["name"].lower() == name:
            print(f"Current quantity: {item['quantity']} {item['unit']}")
            while True:
                try:
                    item["quantity"] = int(input("New Quantity: "))
                    if item["quantity"] < 0:
                        print("Quantity cannot be negative. Please enter a valid number.")
                        continue
                    break
                except ValueError:
                    print("Invalid input. Please enter a valid number.")
            save_inventory(inventory)
            print(f"{item['name']} updated successfully.")
            return
    
    print("Item not found.")
    
def add_to_shopping_list(inventory, shopping_list):
    name = input("Enter the name of the item to add to the shopping list: ").strip().lower()
    if not name:
        print("Item name cannot e empty.")
        return

    inventory_item = next(
        (item for item in inventory if item["name"].casefold() == name.casefold()),
        None,
    )

    if inventory_item is not None:
        if inventory_item["quantity"] > inventory_item["minimum"]:
            print(
                f"{inventory_item['name']} does not need to be bought, we have enough. "

            )
            return
        name = inventory_item["name"]

    if any(item.casefold() == name.casefold() for item in shopping_list):
        print(f"{name} is already in the shopping list.")
        return

    shopping_list.append(name)
    save_shopping_list(shopping_list)
    print(f"{name} has been added to the shopping list.")
    
def main():
    inventory = load_inventory()
    shopping_list = load_shopping_list()

    while True:
        print("\nHome Inventory App")
        print("1. Add item")
        print("2. View inventory")
        print("3. Update quantity")
        print("4. Show shopping list")
        print("5. Add to shopping list")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_item(inventory)
        elif choice == "2":
            view_inventory(inventory)
        elif choice == "3":
            update_quantity(inventory)
        elif choice == "4":
            show_shopping_list(shopping_list)
        elif choice == "5":
            add_to_shopping_list(inventory, shopping_list)
        elif choice == "6":
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()