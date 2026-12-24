def main():
    input_hours = int(input("Enter hours open: "))
    input_vip = input("Is VIP? (y/n): ").lower() == "y"
    print(priority(input_hours, input_vip))

def priority(hours_open, is_vip):
    if hours_open > 48 or is_vip:
        return "high"
    if hours_open > 24:
        return "medium"
    return "low"


main()