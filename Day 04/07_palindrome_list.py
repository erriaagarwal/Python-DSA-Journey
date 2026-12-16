text = []
text.append(input("Enter First item: ").strip().lower())
text.append(input("Enter Second item: ").strip().lower())
text.append(input("Enter Third item: ").strip().lower())
original_text = text.copy()
text.reverse()
if text == original_text:
    print("Palindrome")
else:
    print("Not Palindrome")