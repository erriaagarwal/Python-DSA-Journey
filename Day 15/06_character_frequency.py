def character_frequency(n):
    frequency = {}
    for i in n:
        frequency[i] = frequency.get(i, 0) + 1
    return frequency