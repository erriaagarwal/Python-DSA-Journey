age = int(input("Enter Age: "))
if(age < 0):
    print("The entered age is Invalid")
elif(age < 18 and age > 0):
    print("The person is Underage")
else:
    print("The person meets the voting age requirement")