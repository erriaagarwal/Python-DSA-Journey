print("Welcome to Mathwix Store")

order_value = float(input("Enter your order value: "))

if order_value < 0:
    print("Invalid order value")

else:
    if order_value < 500:
        discount = 0
    elif order_value < 1000:
        discount = 5
    elif order_value < 2000:
        discount = 10
    else:
        discount = 15

    amount_saved = order_value * discount / 100
    final_payable_amount = order_value - amount_saved

    print(f"Original amount: ₹{order_value:.2f}")
    print(f"Discount: {discount}%")
    print(f"Amount saved: ₹{amount_saved:.2f}")
    print(f"Final payable amount: ₹{final_payable_amount:.2f}")