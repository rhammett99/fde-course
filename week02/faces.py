# Define the main function

def main():
    text = input()
    print(convert(text))

# Define the convert function

def convert(s):
    s = s.replace(":)", "🙂")
    s = s.replace(":(", "🙁")
    return s

main()