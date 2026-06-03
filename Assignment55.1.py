#This program accepts a sentence andconvert each word into pig latin
def to_pig_latin(sentence):
    #Split the sentence into words
    words = sentence.split()
    pig_latin_words = []
    for word in words:
        if len(word) > 1:
            pig_word = word[1:] + word[0] + "AY"
            pig_latin_words.append(pig_word.upper())
        else:
            pig_word = word + "AY"
            pig_latin_words.append(pig_word.upper())
    return " ".join(pig_latin_words)
def pig_latin_generator(sentence):
    words = sentence.split(" ")
    pig_latin_words = []
    for word in words:
        pig_word = word[1:].upper() + word[0].upper() + "ay".upper()
        pig_latin_words.append(pig_word)
    pig_latin_sentence = " ".join(pig_latin_words)
    return pig_latin_sentence
if __name__ == "__main__":
    sentence = input("Enter a sentence to convert to pig Latin: ")
    pig_latin_sentence = to_pig_latin(sentence)
    pig_latin_2 = pig_latin_generator(sentence)
    print(f"The pig latin is {pig_latin_sentence}")
    print(f"The pig latin is {pig_latin_2}")


