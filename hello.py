def calculator():
    # Get first number
    num1 = float(input("Enter first number: "))

    # Get operator
    operator = input("Enter operator (+, -, *, /): ")

    # Get second number
    num2 = float(input("Enter second number: "))

    # Perform calculation based on operator
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 == 0:
            print("Error: Division by zero!")
            return
        result = num1 / num2
    else:
        print("Error: Invalid operator!")
        return

    # Display result
    print(f"{num1} {operator} {num2} = {result}")

# Run the calculator
if __name__ == "__main__":
    calculator()