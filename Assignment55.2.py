# This program accepts a string as an argument and returns the number of vowels that the string contains
def count_vowels(string):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in string:
        if ch in vowels:
            count += 1
    return count
def count_consonants(string):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in string:
        if ch.isalpha() and ch not in vowels:
            count += 1
    return count
if __name__ == "__main__":
    text = input(" Enter a string: ")
    vowel_count = count_vowels(text)
    cosonants_count = count_consonants(text)
    print(f"The number of vowels are: {vowel_count}")
    print(f"The number of consonats are: {cosonants_count}")