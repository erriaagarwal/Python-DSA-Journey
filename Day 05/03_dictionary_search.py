words = {
        input("Enter 1st english word: ").strip().lower() : input("Enter its meaning: ").strip().lower(),
        input("Enter 2nd english word: ").strip().lower() : input("Enter its meaning: ").strip().lower(),
        input("Enter 3rd english word: ").strip().lower() : input("Enter its meaning: ").strip().lower(),
        input("Enter 4th english word: ").strip().lower() : input("Enter its meaning: ").strip().lower(),
        input("Enter 5th english word: ").strip().lower() : input("Enter its meaning: ").strip().lower(),
    }
print(words)
search_word = input("Enter word you want to search for in dictionary: ").strip().lower()
print(words.get(search_word, "Word not found"))