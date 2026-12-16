numbers = []
numbers.append(float(input("Enter your 1st number: ")))
numbers.append(float(input("Enter your 2nd number: ")))
numbers.append(float(input("Enter your 3rd number: ")))
numbers.append(float(input("Enter your 4th number: ")))
numbers.append(float(input("Enter your 5th number: ")))
target = float(input("Enter number to search: "))
frequency = numbers.count(target)
if frequency > 0:
    print(f"Occurrences: {frequency}")
else:
    print("Number not found")