def number_frequency(n):
    frequency = {}
    if not n:
        return None
    for i in n:
        frequency[i] = frequency.get(i, 0) + 1
    return max(frequency, key=frequency.get)
n = list(map(int, input("Enter numbers: ").replace(" ", "")))
print(number_frequency(n))