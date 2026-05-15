def add_item(item, cart=None):

    if cart is None:
        cart = []

    cart.append(item)
    return cart


print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", cart=["bread"]))
print(add_item("eggs"))


def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }


def add_to_cart(cart, name, price, qty=1):

    cart["items"].append({
        "name": name,
        "price": price,
        "qty": qty
    })


def update_price(price_tuple, new_price):

    try:
        price_tuple[0] = new_price
    except TypeError:
        print("Tuples are immutable and cannot be changed")


def calculate_total(cart):

    total = 0

    for item in cart["items"]:
        total += item["price"] * item["qty"]

    discount_amount = (total * cart["discount"]) / 100

    final_total = total - discount_amount

    return final_total


cart1 = create_cart("Steffi", 10)
cart2 = create_cart("Aarav", 5)

add_to_cart(cart1, "Laptop", 50000, 1)
add_to_cart(cart1, "Mouse", 500, 2)

add_to_cart(cart2, "Keyboard", 1500, 1)

print("\nCart 1:")
print(cart1)

print("\nCart 2:")
print(cart2)

print("\nCart 1 Total:", calculate_total(cart1))
print("Cart 2 Total:", calculate_total(cart2))

price_tuple = (100, 200)

update_price(price_tuple, 500)