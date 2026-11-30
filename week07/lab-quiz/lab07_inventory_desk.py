class InventoryDesk:
  def __init__(self):
        self.products = {
            "P101": {"name": "Wireless Mouse", "price": 250.0, "stock": 15},
            "P102": {"name": "Mechanical Keyboard", "price": 900.0, "stock": 8},
            "P103": {"name": "USB-C Hub", "price": 450.0, "stock": 12},
        }

    def show_stock(self):
        print("\n--- Current Stock ---")
        for code, info in self.products.items():
            print(f"{code} | {info['name']} | Price: {info['price']} TL | Stock: {info['stock']}")

    def sell(self, code, quantity):
        code = code.strip().upper()
        if code not in self.products:
            print("Product not found.")
        elif quantity <= 0:
            print("Quantity must be greater than zero.")
        elif quantity > self.products[code]["stock"]:
            print("Insufficient stock!")
        else:
            self.products[code]["stock"] -= quantity
            total = quantity * self.products[code]["price"]
            print(f"Sold {quantity} x {self.products[code]['name']}. Total: {total} TL")

    def restock(self, code, quantity):
        code = code.strip().upper()
        if code not in self.products:
            print("Product not found.")
        elif quantity <= 0:
            print("Quantity must be greater than zero.")
        else:
            self.products[code]["stock"] += quantity
            print(f"Restocked {self.products[code]['name']}. New stock: {self.products[code]['stock']}")

    def print_report(self):
        print("\n--- Inventory Report ---")
        total_items = 0
        total_value = 0.0
        for code, info in self.products.items():
            item_value = info["price"] * info["stock"]
            total_items += info["stock"]
            total_value += item_value
            print(f"{code} ({info['name']}): {info['stock']} units | Value: {item_value} TL")
        print(f"Total Units in Stock: {total_items}")
        print(f"Total Inventory Value: {total_value} TL")


desk = InventoryDesk()

desk.show_stock()
desk.sell("p101", 5)
desk.sell("P102", 20)
desk.restock("P102", 4)
desk.print_report()
