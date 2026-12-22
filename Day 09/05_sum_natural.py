nums = int(input("Enter a number: "))
for i in range(1, nums+1):
    total = (nums * (nums + 1)) // 2
print(total)