age = int(input("Enter age: "))

if age < 0:
    print("Invalid age")
elif age < 18:
    print("Underage")
else:
    print("Meets voting age requirement")