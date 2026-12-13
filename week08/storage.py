from pathlib import Path
from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}
    with open(MENU_FILE, "r", encoding="utf-8") as file:
        for line_num, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if line == "":
                continue

            parts = line.split("|")
            if len(parts) != 5:
                print(f"Skipped line {line_num}: {line}")
                continue

            code = parts[0].strip().upper()
            name = parts[1].strip()
            category = parts[2].strip().lower()

            if category not in CATEGORIES:
                print(f"Skipped line {line_num}: {line}")
                continue

            try:
                price = float(parts[3].strip())
                stock = int(parts[4].strip())
            except ValueError:
                print(f"Skipped line {line_num}: {line}")
                continue

            menu[code] = MenuItem(code, name, category, price, stock)
    return menu


def save_menu(menu):
    DATA.mkdir(exist_ok=True)
    with open(MENU_FILE, "w", encoding="utf-8") as file:
        for item in menu.values():
            file.write(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(exist_ok=True)
    with open(ORDERS_FILE, "a", encoding="utf-8") as file:
        file.write(order.to_line() + "\n")


def load_orders():
    if not ORDERS_FILE.exists():
        return []

    orders = []
    with open(ORDERS_FILE, "r", encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()
            if line == "":
                continue

            parts = line.split("|")
            order_id = int(parts[0])
            customer = parts[1]
            items_part = parts[2]
            total = float(parts[3])

            items = {}
            for pair in items_part.split(","):
                code, qty = pair.split(":")
                items[code] = int(qty)

            orders.append((order_id, customer, items, total))
    return orders


def write_report(lines):
    DATA.mkdir(exist_ok=True)
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")
