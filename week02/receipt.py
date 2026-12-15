def main():
    a = int(input("What's a? "))
    b = int(input("What's b? "))
    c = int(input("What's c? "))
    tax = int(input("What's the tax rate? "))
    tip = int(input("What's the tip rate? "))

    total = subtotal(a, b, c)
    print(total)
    print(add_tax(total, tax))
    print(total_with_tip(total, tip))

def subtotal(a, b, c):
    return a + b + c

def add_tax(amount, tax):
    return amount * (1 + tax / 100)

def total_with_tip (amount, tip):
    return amount * (1 + tip / 100)

main()