# As for bill amount and people to split with
bill = input("What was the total bill? ")
people = float(input("How many people to split the bill? "))

# Remove the $ sign from the bill
bill = bill.removeprefix('$')

# Print what people owe
print(f"Each person should pay: {float(bill) / people:.2f}")