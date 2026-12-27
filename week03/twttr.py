def main():
    regular = input("Input: ")
    print("Output:", ommitted(regular))

def ommitted(regular):
    drop_vowel = ""
    for c in regular:
        if c not in {"a", "e", "i", "o", "u", "A", "E", "I","O","U"}:
            drop_vowel += c
    return drop_vowel


main()