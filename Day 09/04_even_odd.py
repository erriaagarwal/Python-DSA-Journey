nums = int(input("enter a number: "))
for i in range(1,nums+1):
    if i%2 == 0:
        print(i)
        i += 1
    elif i%2 != 0:
        print(i)
        i +=1
    
    