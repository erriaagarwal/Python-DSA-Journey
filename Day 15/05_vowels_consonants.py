def vowels_consonents(n):
    vowels = "aeiou"
    vowel_count = 0
    consonant_count = 0
    for i in n:
        if i.isalpha():
            if i in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
    return vowel_count, consonant_count
n = input("Enter text: ").lower()
print(vowels_consonents(n))