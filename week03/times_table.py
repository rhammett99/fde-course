def main():
    number = int(input("Number: "))

    for i in range(12):
        print(f"{i + 1} x {number} = {number*(i+1)}")


main()