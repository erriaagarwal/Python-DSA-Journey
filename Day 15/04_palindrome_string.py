def palindrome(n):
    return n == n[::-1]

n = input("Enter text: ").strip().lower()
print(palindrome(n))