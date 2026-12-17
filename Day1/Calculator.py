num1 = int(input("Enter first number: "))
nume2 = int(input("Enter second number: "))
operation = input("\nEnter operation (+, -, *, /): ")
if operation == "+":
    result = num1 + nume2
    print("\nResult:\n", result)
elif operation == "-":
    result = num1 - nume2
    print("\nResult:\n", result)
elif operation == "*":
    result = num1 * nume2
    print("\nResult:\n", result)
elif operation == "/":
    if nume2 != 0:
        result = num1 / nume2
        print("\nResult:\n ", result)
    else:
        print("\nError: Division by zero is not allowed.")