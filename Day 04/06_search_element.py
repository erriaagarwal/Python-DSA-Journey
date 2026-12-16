fruits = []
fruits.append(input("Enter first fruit: ").strip().lower())
fruits.append(input("Enter second fruit: ").strip().lower())
fruits.append(input("Enter third fruit: ").strip().lower())
fruits.append(input("Enter fourth fruit: ").strip().lower())
fruits.append(input("Enter fifth fruit: ").strip().lower())

find_fruit = input("Enter fruit to search: ").strip().lower()
if find_fruit in fruits:
    print(fruits.index(find_fruit))
else:
    print("Fruit not found")