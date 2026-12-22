nums = int(input("Enter a number: "))

even_numbers = []
odd_numbers = []

even_count = 0
odd_count = 0

for i in range(1, nums + 1):
    if i % 2 == 0:
        even_numbers.append(i)
    else:
        odd_numbers.append(i)

print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)
print("Even count:", len(even_numbers))
print("Odd count:", len(odd_numbers))