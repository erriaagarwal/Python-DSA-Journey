book_prices = {
    input("Enter Book Name: ").strip().lower(): int(input("Enter Book Price: ")),
    input("Enter Book Name: ").strip().lower(): int(input("Enter Book Price: ")),
    input("Enter Book Name: ").strip().lower(): int(input("Enter Book Price: ")),
    input("Enter Book Name: ").strip().lower(): int(input("Enter Book Price: ")),
    input("Enter Book Name: ").strip().lower(): int(input("Enter Book Price: "))
}
find_book = input("Enter book name whose price you want: ").strip().lower()
print(book_prices.get(find_book, "Book Unavailable"))