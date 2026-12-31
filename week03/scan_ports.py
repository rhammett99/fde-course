ENTRIES = ["443", "22", "http", "", "70000", "8080"]


def main():
    good = []
    for text in ENTRIES:
        try:
            port = parse_port(text)
        # If there's a wrong value it'll return this print
        except ValueError as error:
            print("skipped:", text, "|", error)
        else:
            good.append(port)
    print("Good ports:", good)


def parse_port(text):
    port = int(text)
    if port < 1 or port > 65535:
        raise ValueError("port must be 1 to 65535")
    # TODO 2: if port is below 1 or above 65535, raise ValueError
    # with the message: port must be 1 to 65535
    return port

def ask_port():
    while True:
        try:
            return parse_port(input("Port: "))
        except ValueError as error:
            print("Try again:", error)


print("You chose", ask_port())

main()