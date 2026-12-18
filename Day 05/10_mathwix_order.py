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
        sub_total = books.get(select_book) * quantity_book
        if sub_total < 1000:
            discount = 0
            shipping = 50
        elif sub_total < 2000:
            discount = sub_total * 0.05
            shipping = 0
        else:
            discount = sub_total * 0.10
            shipping = 0
        
        final_amount = sub_total - discount + shipping
        print("\n========== MATHWIX ==========")
        print(f"Book Name       : {select_book.title()}")
        print(f"Price per Book  : ₹{books[select_book]:.2f}")
        print(f"Quantity        : {quantity_book}")
        print(f"Subtotal        : ₹{sub_total:.2f}")
        print(f"Discount        : ₹{discount:.2f}")
        print(f"Shipping        : ₹{shipping:.2f}")
        print("-----------------------------")
        print(f"Total Payable   : ₹{final_amount:.2f}")
        print("-----------------------------")
        print("Thank you for shopping!")
    else:
        print("Invalid quantity selected")
else:
    print("Book unavailable")
