def main():
    greeting = input("Give me a greeting: ").strip()
    if greeting.strip().lower() == "hello":
        print("$0")
    elif greeting.strip().lower().startswith("h"):
        print("$20")
    else:
        print("$100")


main()