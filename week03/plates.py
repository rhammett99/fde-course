def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if 2 > len(s) or len(s) > 6:
        return False
    if not s[0:2].isalpha():
        return False
    if not s.isalnum():
        return False
    for c in range(len(s)):
        if s[c].isdigit():
            if s[c] == "0":
                return False
            if not s[c:].isdigit():
                return False
            break
    return True


main()