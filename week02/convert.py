def main():
    text = input("Miles: ")
    print(miles_to_km(text))

def miles_to_km(miles):
    return round(float(miles) * 1.60934, 1)

main()