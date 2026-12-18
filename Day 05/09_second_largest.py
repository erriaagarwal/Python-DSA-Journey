numbers = []
numbers.append(float(input("Enter first number: ")))
numbers.append(float(input("Enter second number: ")))
numbers.append(float(input("Enter third number: ")))
numbers.append(float(input("Enter fourth number: ")))
unique_numbers = set(numbers)
if len(unique_numbers) < 2:
    print("No second largest number exists")
else:
    largest_number = max(unique_numbers)
    unique_numbers.remove(largest_number)
    second_largest_number = max(unique_numbers)
    print(second_largest_number)