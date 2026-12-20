# Modular Retail Inventory & Billing System
import math
import datetime
import billing_utils as bill

inventory = {
    "P101": {"name": "Laptop", "price": 50000, "stock": 5, "category": "Electronics"},
    "P102": {"name": "Mouse", "price": 500, "stock": 20, "category": "Electronics"},
    "P103": {"name": "Shirt", "price": 1000, "stock": 10, "category": "Clothing"},
    "P104": {"name": "Shoes", "price": 2000, "stock": 8, "category": "Fashion"}
}

cart = []
promo_items = {"Electronics", "Clothing"}

while True:
    print("\n===== RETAIL BILLING SYSTEM =====")
    print("1. Display Inventory")
    print("2. Add to Cart")
    print("3. View Cart")
    print("4. Generate Invoice")
    print("5. Exit")

    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Invalid input!")
        continue

    if choice == 1:
        for code, item in inventory.items():
            print(code, item)

    elif choice == 2:
        code = input("Enter product code: ").upper()
        try:
            quantity = int(input("Enter quantity: "))
            bill.add_to_cart(inventory, cart, code, quantity)
        except ValueError:
            print("Invalid quantity!")

    elif choice == 3:
        if not cart:
            print("Cart is empty!")
        else:
            categories = {item["category"] for item in cart}

            for item in cart:
                print(item["name"], "x", item["quantity"])

            print("Subtotal:", bill.calculate_total(cart))
            print("Unique Categories:", categories)
            print("Promotional Categories:", categories & promo_items)
            print("Other Categories:", categories - promo_items)

    elif choice == 4:
        if not cart:
            print("Cart is empty!")
            continue

        subtotal = bill.calculate_total(cart)
        discount = bill.calculate_discount(subtotal)
        amount = subtotal - discount
        gst = bill.calculate_gst(amount)
        total = amount + gst

        print("\nDate and Time:",
              datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
        print("Rounded Amount:", math.ceil(total))

        bill.print_invoice(cart, discount, gst, total)
        break

    elif choice == 5:
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice!")

