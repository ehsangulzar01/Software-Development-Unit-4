"""Unit 4 Consolidate - Task 1: Simple Inventory Management System with CSV persistence."""

import csv
from pathlib import Path
from typing import Callable, TypeVar

T = TypeVar("T", int, float)
DEFAULT_INVENTORY_FILE = Path(__file__).with_name("inventory.csv")
FIELDNAMES = ["name", "quantity", "price", "in_stock"]


def get_non_negative_number(prompt: str, converter: Callable[[str], T], label: str) -> T:
    """Prompt the user until a valid non-negative int or float is entered."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = converter(raw_value)
        except ValueError:
            print(f"Invalid input. Please enter a valid {label}.")
            continue

        if value < 0:
            print("Value cannot be negative. Please try again.")
            continue

        return value


def get_non_empty_text(prompt: str) -> str:
    """Prompt the user until a non-empty string is entered."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Input cannot be empty. Please try again.")


def load_inventory(file_path: Path = DEFAULT_INVENTORY_FILE) -> dict[str, dict[str, object]]:
    """Load inventory records from a CSV file if it exists."""
    inventory: dict[str, dict[str, object]] = {}
    if not file_path.exists():
        return inventory

    with file_path.open(mode="r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            name = (row.get("name") or "").strip()
            if not name:
                continue
            quantity = int(row["quantity"])
            price = float(row["price"])
            in_stock = quantity > 0
            inventory[name.lower()] = {
                "name": name,
                "quantity": quantity,
                "price": price,
                "in_stock": in_stock,
            }
    return inventory


def save_inventory(
    inventory: dict[str, dict[str, object]],
    file_path: Path = DEFAULT_INVENTORY_FILE,
) -> None:
    """Persist all inventory records to a CSV file."""
    with file_path.open(mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        writer.writeheader()
        for item in inventory.values():
            writer.writerow(item)


def add_or_update_product(
    inventory: dict[str, dict[str, object]],
    file_path: Path = DEFAULT_INVENTORY_FILE,
) -> None:
    """Add a new product or update an existing product's quantity and price."""
    name = get_non_empty_text("Enter product name: ")
    quantity = get_non_negative_number("Enter quantity (whole number): ", int, "whole number")
    price = get_non_negative_number("Enter unit price: ", float, "number")
    in_stock = quantity > 0

    key = name.lower()
    action = "Updated" if key in inventory else "Added"
    inventory[key] = {
        "name": name,
        "quantity": quantity,
        "price": price,
        "in_stock": in_stock,
    }
    save_inventory(inventory, file_path)
    print(f"{action} '{name}' (Qty: {quantity}, Price: {price:.2f}, In Stock: {in_stock}).")


def update_stock_quantity(
    inventory: dict[str, dict[str, object]],
    file_path: Path = DEFAULT_INVENTORY_FILE,
) -> None:
    """Update the quantity of an existing product in the inventory."""
    if not inventory:
        print("Inventory is empty.")
        return

    name = get_non_empty_text("Enter product name to update: ")
    key = name.lower()
    if key not in inventory:
        print(f"Product '{name}' was not found in inventory.")
        return

    new_quantity = get_non_negative_number("Enter new quantity: ", int, "whole number")
    inventory[key]["quantity"] = new_quantity
    inventory[key]["in_stock"] = new_quantity > 0
    save_inventory(inventory, file_path)
    print(f"Updated '{inventory[key]['name']}' quantity to {new_quantity}.")


def display_inventory(inventory: dict[str, dict[str, object]]) -> None:
    """Display all inventory items and the total inventory value."""
    print("\n=== Current Inventory ===")
    if not inventory:
        print("No products in inventory.")
        return

    total_value = 0.0
    print(f"{'Product':<20} {'Qty':>6} {'Price':>10} {'In Stock':>10} {'Value':>12}")
    print("-" * 62)
    for item in inventory.values():
        name = str(item["name"])
        quantity = int(item["quantity"])
        price = float(item["price"])
        in_stock = bool(item["in_stock"])
        item_value = quantity * price
        total_value += item_value
        print(f"{name:<20} {quantity:>6} {price:>10.2f} {str(in_stock):>10} {item_value:>12.2f}")

    print("-" * 62)
    print(f"{'Total Inventory Value:':<49} {total_value:>12.2f}")


def main(file_path: Path = DEFAULT_INVENTORY_FILE) -> None:
    """Run the interactive inventory management system."""
    inventory = load_inventory(file_path)
    print("=== Simple Inventory Management System ===")
    print(f"Loaded {len(inventory)} item(s) from {file_path.name}.")

    while True:
        print("\nMenu:")
        print("1. Add / Update product")
        print("2. Update product quantity")
        print("3. Display inventory")
        print("4. Save and exit")

        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_or_update_product(inventory, file_path)
        elif choice == "2":
            update_stock_quantity(inventory, file_path)
        elif choice == "3":
            display_inventory(inventory)
        elif choice == "4":
            save_inventory(inventory, file_path)
            print(f"Inventory saved to {file_path.name}. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
