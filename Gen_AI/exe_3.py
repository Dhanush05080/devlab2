num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Choose operation: +, -, *, /")
operation = input("Enter operation: ")

if operation == "+":
    print("Result:", num1 + num2)
elif operation == "-":
    print("Result:", num1 - num2)
elif operation == "*":
    print("Result:", num1 * num2)
elif operation == "/":
    print("Result:", num1 / num2)
else:
    print("Invalid operation")
