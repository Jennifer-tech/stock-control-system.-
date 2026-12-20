from storage import STOCK_FILE, save_json
from validators import (
    prompt_confirmation,
    prompt_int,
    prompt_non_empty,
)


def add_product(stock: dict) -> None:
    print("\n--- Add Product ---")
    model = prompt_non_empty("Model number: ").upper()
    if model in stock:
        print(f"Error: A product with model number '{model}' already exists.")
        return

    name = prompt_non_empty("Product name: ")
    quantity = prompt_int("Initial quantity in stock: ", min_value=0)

    stock[model] = {"name": name, "quantity": quantity}
    if save_json(STOCK_FILE, stock):
        print(f"Product '{model}' ({name}) added with {quantity} in stock.")


def remove_product(stock: dict) -> None:
    print("\n--- Remove Product ---")
    if not stock:
        print("The stock list is currently empty.")
        return

    model = prompt_non_empty("Model number to remove: ").upper()
    if model not in stock:
        print(f"Error: Model number '{model}' was not found.")
        return

    product_name = stock[model]["name"]
    if prompt_confirmation(f"Remove '{model}' ({product_name})?"):
        del stock[model]
        if save_json(STOCK_FILE, stock):
            print(f"Product '{model}' removed.")
    else:
        print("Removal cancelled.")


def update_stock(stock: dict) -> None:
    print("\n--- Update Stock ---")
    if not stock:
        print("The stock list is currently empty.")
        return

    model = prompt_non_empty("Model number: ").upper()
    if model not in stock:
        print(f"Error: Model number '{model}' was not found.")
        return

    current_qty = stock[model]["quantity"]
    print(f"Selected: {stock[model]['name']} (Current stock: {current_qty})")
    print("  1. Purchase (add stock)")
    print("  2. Sale (remove stock)")
    print("  0. Cancel")

    action = prompt_int("Choose transaction type: ", min_value=0, max_value=2)
    if action == 0:
        print("Stock update cancelled.")
        return

    amount = prompt_int("Enter quantity: ", min_value=1)

    if action == 1:
        new_qty = current_qty + amount
    else:
        if amount > current_qty:
            print(
                f"Error: Insufficient stock. Cannot sell {amount} unit(s); "
                f"only {current_qty} available."
            )
            return
        new_qty = current_qty - amount

    stock[model]["quantity"] = new_qty
    if save_json(STOCK_FILE, stock):
        print(f"Stock updated for '{model}': {current_qty} -> {new_qty}.")


def display_stock_list(stock: dict) -> None:
    print("\n--- Current Stock List ---")
    if not stock:
        print("No products currently in stock.")
        return

    model_w, name_w, qty_w = 14, 32, 10
    header = f"{'MODEL':<{model_w}} | {'PRODUCT':<{name_w}} | {'STOCK':>{qty_w}}"
    separator = "-" * len(header)

    print(separator)
    print(header)
    print(separator)
    for model in sorted(stock.keys()):
        item = stock[model]
        name = item["name"]
        display_name = name if len(name) <= name_w else name[: name_w - 3] + "..."
        print(f"{model:<{model_w}} | {display_name:<{name_w}} | {item['quantity']:>{qty_w}}")
    print(separator)