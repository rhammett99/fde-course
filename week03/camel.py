# Main function: Ask for camelCase, print snake_case
def main():
    camel = input("camelCase: ")
    print("snake_case:", to_snake(camel))

# Snake to camel function
def to_snake(camel):
    snake = ""
    for c in camel:
        if c.isupper():
            snake += "_" + c.lower()
        else:
            snake += c
    return snake

main()