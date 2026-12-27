def word_frequency(n):
    frequency = {}
    for i in n:
        frequency[i] = frequency.get(i, 0) + 1
    return frequency
n = input("Enter text: ").lower().split()
print(word_frequency(n))