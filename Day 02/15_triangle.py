a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))
if a+b > c and b+c > a and a+c > b : #Triangle inequality theorem
    if(a == b == c):
        print("Eqilaterial Triangle")
    elif(a == b or a == c):
        print("Isosceles Triangle")
    else:
        print("Scalene Triangle")
else:
    print("Triangle Invalid")