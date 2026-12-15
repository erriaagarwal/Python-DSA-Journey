num_1 = float(input("Enter first number: "))
num_2 = float(input("Enter second number: "))

operation = input(
    "Select an operator (+, -, *, /, //, %, **): "
).strip()

if operation in ("/", "//", "%") and num_2 == 0:
    print("Cannot divide by zero")

elif operation == "**" and num_1 == 0 and num_2 < 0:
    print("Zero cannot be raised to a negative power")

elif operation == "+":
    print(num_1 + num_2)

elif operation == "-":
    print(num_1 - num_2)

elif operation == "*":
    print(num_1 * num_2)

elif operation == "/":
    print(num_1 / num_2)

elif operation == "//":
    print(num_1 // num_2)

elif operation == "%":
    print(num_1 % num_2)

elif operation == "**":
    print(num_1 ** num_2)

else:
    print("Invalid operator selected")