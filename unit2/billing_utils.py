
def calculate_discount(total):
    if total >= 5000:
        return total * 0.20
    elif total >= 2000:
        return total * 0.10
    elif total >= 1000:
        return total * 0.05
    return 0


def calculate_gst(amount):
    return amount * 0.18


def add_to_cart(inventory, cart, code, quantity):
    if code not in inventory:
        print("Invalid product code!")
    elif quantity <= 0:
        print("Invalid quantity!")
    elif quantity > inventory[code]["stock"]:
        print("Insufficient stock!")
    else:
        cart.append({
            "name": inventory[code]["name"],
            "price": inventory[code]["price"],
            "quantity": quantity,
            "category": inventory[code]["category"]
        })
        inventory[code]["stock"] -= quantity
        print("Item added successfully!")


def calculate_total(cart):
    return sum(item["price"] * item["quantity"] for item in cart)


def print_invoice(cart, discount, gst, total):
    print("\n========== INVOICE ==========")
    for item in cart:
        amount = item["price"] * item["quantity"]
        print(item["name"], "x", item["quantity"], "=", amount)

    print("-----------------------------")
    print("Subtotal:", round(calculate_total(cart), 2))
    print("Discount:", round(discount, 2))
    print("GST:", round(gst, 2))
    print("Final Amount:", round(total, 2))
    print("=============================")
