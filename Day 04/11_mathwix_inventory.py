books = []
books.append(input("Enter first book name: "))
books.append(input("Enter second book name: "))
books.append(input("Enter third book name: "))
books.append(input("Enter fourth book name: "))
books.append(input("Enter fifth book name: "))
add_book = input("Enter book name you want to add to list: ")
books.append(add_book)
remove_book = input("Enter book name you want to remove: ")
books.remove(remove_book)
search_book = input("Enter book you want to search: ")
if search_book in books:
    print(f"book is present at index {books.index(search_book)}")
else:
    print("book unavailable")
print(books)
print(len(books))
books.sort()
print(books)