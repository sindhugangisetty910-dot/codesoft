
def calculator():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("\nChoose an operation:")
    print("+ : Addition")
    print("- : Subtraction")
    print("* : Multiplication")
    print("/ : Division")

    op = input("Enter your choice: ")

    if op == "+":
        print("Result =", a + b)

    elif op == "-":
        print("Result =", a - b)

    elif op == "*":
        print("Result =", a * b)

    elif op == "/":
        if b != 0:
            print("Result =", a / b)
        else:
            print("Cannot divide by zero!")

    else:
        print("Invalid operation!")


calculator()
