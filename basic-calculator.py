while True:
    # Get user input
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    operation = input("Choose an operation (+, -, *, /): ")

    # Calculate result
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        if num2 == 0:
            result = "Error: Cannot divide by zero"
        else:
            result = num1 / num2
    else:
        result = None
        print("Invalid operation")

    # Print result if valid
    if result is not None:
        print(f"Here's your answer: {result}")

    # Ask to continue
    again = input("Do you want to calculate again? (y/n): ")
    if again.lower() != 'y':
        break

result = float(input("Enter the first number: "))
while True:
    operation = operation = input("Choose an operation (+, -, *, /): ")
    num2 = float(input("Enter the next number: "))

    if operation == '+':
        result = result + num2
    elif operation == '-':
        result = result - num2
    elif operation == '*':
        result = result * num2
    elif operation == '/':
        if num2 == 0:
            print("Error: Cannot divide by zero")
            continue
        else:
            result = result / num2
    else:
        print("Invalid operation")
        continue
    print(f"Here's your answer: {result}" )

    again = input("Do you want to continue with this result? (y/n): ")
    if again.lower() != 'y':
        break

