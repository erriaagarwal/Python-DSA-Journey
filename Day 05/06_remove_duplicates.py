numbers = []
numbers.append(float(input("Enter your 1st number: ")))
numbers.append(float(input("Enter your 2nd number: ")))
numbers.append(float(input("Enter your 3rd number: ")))
numbers.append(float(input("Enter your 4th number: ")))
numbers.append(float(input("Enter your 5th number: ")))
print(numbers)
unique_nums = set(numbers)
print(unique_nums)
print(len(numbers))
print(len(unique_nums))
a = (len(numbers)) - (len(unique_nums))
print(a)
if len(numbers) != len(unique_nums):
    print("True, Duplicates exist")
else:
    print("False, No duplicates")