# Simple Calculator
# Author: Prince Ramina
# CodSoft Python Internship - Task 2

def calculate(num1, num2, operator):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            return None
        return num1 / num2

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  That's not a valid number, try again.")

def main():
    print("================================")
    print("    Prince Ramina's Calculator    ")
    print("================================")

    ops = {
        "1": "+",
        "2": "-",
        "3": "*",
        "4": "/",
    }

    while True:
        print("\nPick an operation:")
        print("  1. Addition       (+)")
        print("  2. Subtraction    (-)")
        print("  3. Multiplication (*)")
        print("  4. Division       (/)")
        print("  5. Quit")

        choice = input("\n>> ").strip()

        if choice == "5":
            print("  Closing calculator. Bye!")
            break

        if choice not in ops:
            print("  Invalid option, please choose 1-5.")
            continue

        operator = ops[choice]

        num1 = get_number("  Enter first number: ")
        num2 = get_number("  Enter second number: ")

        result = calculate(num1, num2, operator)

        if result is None:
            print("  Oops! Can't divide by zero.")
        else:
            print(f"\n  {num1} {operator} {num2} = {result}")

if __name__ == "__main__":
    main()
