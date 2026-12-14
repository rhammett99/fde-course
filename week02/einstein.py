# Ask the user for a mass in kg
m = input("Enter a mass in kg: ")

# Convert the input from a text to a number
m = int(m)

# Set the speed of light
c = 300000000

# Claculate energy with E = mc^2
E = m * c ** 2

# Print the energy
print(E)