products = [
    {"name": "Keyboard", "price": 49.99, "stock": 12},
    {"name": "Mouse", "price": 19.99, "stock": 3},
    {"name": "Monitor", "price": 189.00, "stock": 5},
    {"name": "Webcam", "price": 59.50, "stock": 0},
    {"name": "Headset", "price": 79.00, "stock": 8},
    {"name": "Dock", "price": 129.00, "stock": 2},
]

#for product in products:
#    print(product["name"], product["price"], product["stock"], sep=", ")

def total_value(products):
    total = 0
    for product in products:
        total = total + product["price"] * product["stock"]
    return total

def low_stock(products, limit):
    names = []
    for product in products:
        if product["stock"] < limit:
            names.append(product["name"])
    return names


print(f"Total value: {total_value(products):.2f}")

print(f"Low stock: {low_stock(products, 5)}")