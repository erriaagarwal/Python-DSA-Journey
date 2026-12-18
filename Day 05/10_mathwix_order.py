books = {
    "math" : 499,
    "english" : 349,
    "sst" : 876,
    "hindi" : 345,
    "science" : 234
}
print("Our Currently available books and its prices are: ")
print(books)
select_book = input("Enter book name you want to select: ").strip().lower()
if select_book in books:
    quantity_book = int(input("Enter quantity you want: "))
    if quantity_book > 0:
        sub_total = dict.get(select_book) * quantity_book
        if sub_total < 1000:
            discount = 0
            shipping = 50
        elif sub_total >=1000 or sub_total < 2000:
            discount = 5
            shipping = 0
        else:
            discount = 10
            shipping = 0
        
        final_amount = sub_total + discount + shipping
        print(select_book)
        print(quantity_book)
        print(sub_total)
        print(final_amount)
    else:
        print("Invalid quantity selected")
else:
    print("Book unavailable")
