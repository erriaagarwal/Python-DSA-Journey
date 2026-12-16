cart = []
cart.append(float(input("Enter amount of first item: ")))
cart.append(float(input("Enter amount of second item: ")))
cart.append(float(input("Enter amount of third item: ")))
cart.append(float(input("Enter amount of fourth item: ")))
cart.append(float(input("Enter amount of fifth item: ")))
print(len(cart))
print(sum(cart))
print(min(cart))
print(max(cart))
cart.append(float(input("Enter another item price you want to add: ")))
total_cart_value = sum(cart)
print(total_cart_value)
if total_cart_value >= 2000:
    discount = 10
    amount_saved = total_cart_value * discount / 100
    final_payable_amount = total_cart_value - amount_saved
    print("Amount to be paid after 10 percent discount is:")
    print(final_payable_amount)
else:
    print(f"Amount to be paid is {total_cart_value}")