numbers = []
numbers.append(float(input("Enter your 1st number: ")))
numbers.append(float(input("Enter your 2nd number: ")))
numbers.append(float(input("Enter your 3rd number: ")))
numbers.append(float(input("Enter your 4th number: ")))
numbers.append(float(input("Enter your 5th number: ")))
print(numbers)
numbers[0], numbers[-1] = numbers[-1], numbers[0]
print(numbers)