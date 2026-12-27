def main():
    camel = input("camelCase: ")
    print("snake_case:", to_snake(camel))

def to_snake(camel):
    snake = ""
    for c in camel:
        if c.isupper():
            snake += "_" + c.lower()
        else:
            snake += c
    return snake

main()