def get_number(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def format_number(value):
    return int(value) if value.is_integer() else value


def calculate(num1, num2, operation):
    if operation in ("1", "+"):
        return "+", num1 + num2
    if operation in ("2", "-"):
        return "-", num1 - num2
    if operation in ("3", "*"):
        return "*", num1 * num2
    if operation in ("4", "/"):
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return "/", num1 / num2
    raise ValueError("Invalid operation choice.")


def main():
    while True:
        print("\n===== SIMPLE CALCULATOR =====")
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        print("\nChoose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")

        operation = input("Enter choice (1-4 or +, -, *, /): ").strip()

        try:
            symbol, result = calculate(num1, num2, operation)
            print(
                f"\nResult: {format_number(num1)} {symbol} {format_number(num2)} = {format_number(result)}"
            )
        except (ValueError, ZeroDivisionError) as error:
            print(f"\nError: {error}")

        again = input("\nDo another calculation? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()


