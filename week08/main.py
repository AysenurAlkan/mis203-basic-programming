from cafe import CATEGORIES, Order
from storage import load_menu, save_menu, append_order, load_orders, write_report


def take_order(menu):
    customer = input("Customer name: ").strip()
    if customer == "":
        print("Customer name cannot be empty.")
        return

    orders = load_orders()
    order_id = len(orders) + 1
    order = Order(order_id, customer)

    while True:
        code = input("Item code (or done): ").strip().upper()
        if code == "DONE":
            break

        if code not in menu:
            print("Unknown code.")
            continue

        qty_text = input("Quantity: ").strip()
        try:
            qty = int(qty_text)
        except ValueError:
            print("Enter a whole number.")
            continue

        if qty < 1:
            print("Quantity must be at least 1.")
            continue

        item = menu[code]
        if not item.can_sell(qty):
            print(f"Not enough stock. Available: {item.stock}")
            continue

        order.add(item, qty)
        print(f"Added: {qty} x {item.name}")

    if len(order.lines) == 0:
        print("Order cancelled (no items).")
    else:
        print(order.receipt())
        append_order(order)
        save_menu(menu)


def show_history():
    orders = load_orders()
    if len(orders) == 0:
        print("No orders yet.")
        return

    for order_id, customer, items, total in orders:
        total_items = sum(items.values())
        print(f"{order_id} | {customer} | {total_items} items | {total:.2f} TRY")


def make_report(menu):
    orders = load_orders()
    order_count = len(orders)

    total_revenue = 0.0
    product_counts = {}
    category_counts = {}
    for cat in CATEGORIES:
        category_counts[cat] = 0

    for order_id, customer, items, total in orders:
        total_revenue += total
        for code, qty in items.items():
            if code in product_counts:
                product_counts[code] += qty
            else:
                product_counts[code] = qty

            if code in menu:
                cat = menu[code].category
                category_counts[cat] += qty

    if order_count > 0:
        average_order = total_revenue / order_count
    else:
        average_order = 0.0

    best_code = None
    best_qty = 0
    for code, qty in product_counts.items():
        if qty > best_qty:
            best_qty = qty
            best_code = code

    if best_code is not None and best_code in menu:
        best_seller_text = f"{menu[best_code].name} ({best_qty})"
    elif best_code is not None:
        best_seller_text = f"{best_code} ({best_qty})"
    else:
        best_seller_text = "none"

    low_stock_list = []
    for item in menu.values():
        if item.stock < 5:
            low_stock_list.append(f"{item.name} ({item.stock})")

    if len(low_stock_list) > 0:
        low_stock_text = ", ".join(low_stock_list)
    else:
        low_stock_text = "none"

    lines = [
        f"Orders: {order_count}",
        f"Revenue: {total_revenue:.2f} TRY",
        f"Average order: {average_order:.2f} TRY",
        f"Best seller: {best_seller_text}",
        "Items sold by category:",
    ]
    for cat in CATEGORIES:
        lines.append(f"  {cat}: {category_counts[cat]}")
    lines.append(f"Low stock: {low_stock_text}")

    for line in lines:
        print(line)

    write_report(lines)
    print("Report saved to data/report.txt")


def main():
    try:
        menu = load_menu()
    except FileNotFoundError:
        print("data/menu.txt not found. Create it first.")
        return

    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        command = input("\nmenu / order / history / report / quit: ").strip().lower()

        if command == "menu":
            for item in menu.values():
                print(item)
        elif command == "order":
            take_order(menu)
        elif command == "history":
            show_history()
        elif command == "report":
            make_report(menu)
        elif command == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
