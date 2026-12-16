numbers = []
num_1 = float(input("Enter your 1st number: "))
num_2 = float(input("Enter your 2nd number: "))
num_3 = float(input("Enter your 3rd number: "))
num_4 = float(input("Enter your 4th number: "))
num_5 = float(input("Enter your 5th number: "))
numbers.append(num_1)
numbers.append(num_2)
numbers.append(num_3)
numbers.append(num_4)
numbers.append(num_5)
occurence = float(input("Enter the number whose occurence is required: "))
if occurence in numbers:
    print(numbers.count(occurence))
else:
    print("Number not found")