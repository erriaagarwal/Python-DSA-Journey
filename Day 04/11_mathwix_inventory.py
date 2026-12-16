books = ['maths','science','english','sst']
print("Welcome to mathwix inventory: \nSelect your choice number \n1. Add a book \n2. Remove a book \n3. Search for a book \n4. Display all books \n5.Display total number of books \n6. Sort books alphabetically")
choice = input("Enter your choice number: ")

if choice == "1":
    books.append(input("Enter book name you want to add: "))
    print(books)

elif choice == "2":
    book = input("Enter book name you want to remove: ").strip().lower()

    if book in books:
        books.remove(book)
        print(books)
    else:
        print("Book not found")

elif choice == "3":
    search = input("Enter book name you want to search: ")
    if search in books:
        print(books.index(search))
    else:
        print("book not found")

elif choice == "4":
    print(books)

elif choice == "5":
    print(len(books))

elif choice == "6":
    books.sort()
    print(books)

else:
     print("incorrect menu selection")