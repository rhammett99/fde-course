# Prompt the user for a time
def main():
    time = input("Enter a time: ")
    if convert(time) >= 7.0 and convert(time) <= 8.0:
        print("breakfast time")
    elif convert(time) >= 12.0 and convert(time) <= 13.0:
        print("lunch time")
    elif convert(time) >= 18.0 and convert(time) <= 19.0:
        print("dinner time")

# Convert the time
def convert(time):
    hours, minutes = time.split(":")
    return float(hours) + float(minutes) / 60

if __name__ == "__main__":
    main()