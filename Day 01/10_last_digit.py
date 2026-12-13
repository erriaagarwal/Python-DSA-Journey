#finding last digit of number
#indexing method
a = input("Enter number")
length = len(a)
print(a[length - 1]) #length -1 as len gives value 3 while in indexing it starts from 0 so it gives last value on 2 that is why we took reverse indexing that starts from negative indexing
#another method is using modulus operator as it gives remainder and any number modulus 10 will give me the last digit as remainder
b = int(input("Enter number"))
print(f"Last digit is {b % 10}")