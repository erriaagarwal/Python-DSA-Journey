fruits = []
num_1 = input("Enter your 1st fruit: ")
num_2 = input("Enter your 2nd fruit: ")
num_3 = input("Enter your 3rd fruit: ")
num_4 = input("Enter your 4th fruit: ")
num_5 = input("Enter your 5th fruit: ")
fruits.append(num_1)
fruits.append(num_2)
fruits.append(num_3)
fruits.append(num_4)
fruits.append(num_5)
print(fruits)
find_fruit = input("Enter your fruit you want to search: ")
if find_fruit in fruits:
    print(fruits.index(find_fruit))
else:
    print("Fruit not found")