nums = int(input("Enter a number: "))

even_numbers = []
odd_numbers = []

even_count = 0
odd_count = 0

for i in range(1, nums + 1):
    if i % 2 == 0:
        even_numbers.append(i)
        even_count += 1
    else:
        odd_numbers.append(i)
        odd_count += 1

print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)
print("Even count:", even_count)
print("Odd count:", odd_count)