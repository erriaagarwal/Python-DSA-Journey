print("Welcome to Mathwix Store")
order_value = float(input("Enter your order value: "))
if order_value < 0:
    print("Incorrect Order Value")
if order_value < 500 and order_value >=0:
    discount = 0
if order_value >= 500 and order_value < 1000:
    discount = 5
if order_value >= 1000 and order_value < 2000:
    discount = 10
if order_value >= 2000:
    discount = 15
amount_saved = order_value * (discount/100)
Final_payable_amount = order_value - amount_saved
print("Original Amount: ", order_value)
print("Discount: ", discount)
print("Amount Saved: ", amount_saved)
print("Final Payable Amount: ", Final_payable_amount)