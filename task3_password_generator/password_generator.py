# Password Generator
# Author: Prince Ramina
# CodSoft Python Internship - Task 3

import random
import string

def build_charset(use_upper, use_digits, use_symbols):
    charset = string.ascii_lowercase
    if use_upper:
        charset += string.ascii_uppercase
    if use_digits:
        charset += string.digits
    if use_symbols:
        charset += string.punctuation
    return charset

def make_password(length, charset):
    return "".join(random.choice(charset) for _ in range(length))

def yes_or_no(prompt):
    return input(prompt + " (y/n): ").strip().lower() == "y"

def main():
    print("==================================")
    print("      Password Generator          ")
    print("==================================")

    while True:
        try:
            length = int(input("\nHow long should the password be? "))
            if length < 6:
                print("  Minimum length is 6 for a decent password.")
                continue
            break
        except ValueError:
            print("  Please enter a number.")

    print("\nCustomize your password:")
    use_upper   = yes_or_no("  Include UPPERCASE letters?")
    use_digits  = yes_or_no("  Include numbers (0-9)?")
    use_symbols = yes_or_no("  Include symbols (!@#...)?")

    charset = build_charset(use_upper, use_digits, use_symbols)

    try:
        count = int(input("\nHow many passwords do you want? "))
        if count < 1:
            count = 1
    except ValueError:
        count = 1

    print(f"\n  Here are your {count} password(s):\n")
    for i in range(1, count + 1):
        pwd = make_password(length, charset)
        print(f"  {i}. {pwd}")

    print("\n  Keep your passwords safe!")

if __name__ == "__main__":
    main()
