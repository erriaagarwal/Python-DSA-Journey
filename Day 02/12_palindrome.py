text = input("Enter your text: ")
reverse_text = text[::-1]
if(text == reverse_text):
    print("It is a palindrome")
else:
    print("Not palindrome")