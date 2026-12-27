def character_frequency(n):
    frequency = {}

    for i in n:
        frequency[i] = frequency.get(i, 0) + 1

    for i in n:
        if frequency[i] == 1:
            return i

    return None 