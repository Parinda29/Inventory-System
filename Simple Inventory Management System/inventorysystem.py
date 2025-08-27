import heapq
from collections import deque

inventory = [
    ["Sofa", "Living Room", 5, 25000],
    ["Dining Table", "Dining Room", 3, 1000],
    ["Chair", "Living Room", 10, 5000],
    ["Bed", "Bedroom", 4, 5500],
    ["Wardrobe", "Bedroom", 2, 6000],
    ["Coffee Table", "Living Room", 6, 8000],
]

def show_inventory():
    print("\n----- Inventory Report -----")
    print("{:<15} {:<15} {:<10} {:<10}".format("Product", "Category", "Qty", "Price"))
    for product in inventory:
        print("{:<15} {:<15} {:<10} {:<10}".format(*product))

def add_product():
    name = input("Enter product name: ")
    category = input("Enter category: ")
    qty = int(input("Enter quantity: "))
    price = float(input("Enter price: "))
    inventory.append([name, category, qty, price])
    print(name, "added to inventory.")

def update_stock():
    name = input("Enter product name to update: ")
    for product in inventory:
        if product[0].lower() == name.lower():
            qty = int(input("Enter new quantity: "))
            product[2] = qty
            print("Stock updated for", name)
            return
    print("Product not found.")

composite_products = {
    "Bedroom Set": ["Bed", "Wardrobe"],
    "Living Set": ["Sofa", "Coffee Table", "Chair"]
}

def get_price(product_name):
    for product in inventory:
        if product[0].lower() == product_name.lower():
            return product[3]
    return 0

def composite_cost(name):
    if name in composite_products:
        total = 0
        for part in composite_products[name]:
            total += composite_cost(part)
        return total
    else:
        return get_price(name)
    
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class TransactionLedger:
    def __init__(self):
        self.head = None

    def add_transaction(self, action):
        new_node = Node(action)
        new_node.next = self.head
        self.head = new_node

    def show_transactions(self):
        print("\n----- Transaction Ledger ----")
        current = self.head
        if not current:
            print("No transactions yet.")
        while current:
            print(current.data)
            current = current.next

ledger = TransactionLedger()

order_queue = deque()

def add_order(order):
    order_queue.append(order)
    print("Order added:", order)

def process_order():
    if order_queue:
        order = order_queue.popleft()
        print("Processed order:", order)
    else:
        print("No orders in queue.")

truck_stack = []

def load_truck(item):
    truck_stack.append(item)
    print("Loaded onto truck:", item)

def unload_truck():
    if truck_stack:
        item = truck_stack.pop()
        print("Unloaded from truck:", item)
    else:
        print("Truck is empty.")

def main():
    while True:
        print("\n---- Warehouse Management System ----")
        print("1. Show Inventory")
        print("2. Add Product")
        print("3. Update Stock")
        print("4. Calculate Composite Product Cost")
        print("5. Show Transactions")
        print("6. Add Order (Queue)")
        print("7. Process Order (Queue)")
        print("8. Load Truck (Stack)")
        print("9. Unload Truck (Stack)")
        print("0. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            show_inventory()
        elif choice == "2":
            add_product()
            ledger.add_transaction("Product added")
        elif choice == "3":
            update_stock()
            ledger.add_transaction("Stock updated")
        elif choice == "4":
            name = input("Enter composite product name: ")
            cost = composite_cost(name)
            print("Total cost of", name, "=", cost)
        elif choice == "5":
            ledger.show_transactions()
        elif choice == "6":
            order = input("Enter order: ")
            add_order(order)
            ledger.add_transaction("Order added: " + order)
        elif choice == "7":
            process_order()
            ledger.add_transaction("Order processed")
        elif choice == "8":
            item = input("Enter item to load: ")
            load_truck(item)
            ledger.add_transaction("Truck loaded: " + item)
        elif choice == "9":
            unload_truck()
            ledger.add_transaction("Truck unloaded")
        elif choice == "0":
            print("System is Exiting.")
            break
        else:
            print("Invalid choice.")

main()
