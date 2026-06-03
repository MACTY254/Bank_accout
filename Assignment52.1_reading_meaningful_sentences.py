#This program reads meaningful sentences from a file, picks a subject, a verb and object randomly and combines them to a new sentence
import random
import time
def read_sentences(filename):
    with open(filename, "r") as file:
        sentences = [line.strip().lower() for line in file.readlines()]
    return sentences
#subject = ["she", "he", "you", "i", "it", "they", "we", "He was"]
subject = read_sentences(filename="subject.txt")
verbs = read_sentences(filename="verbs.txt")
object = read_sentences(filename="object.txt")
meaningful_sentences = read_sentences(filename="meaningful_sentences.txt")
def generate_sentences(subject, verbs, object):
    subject = random.choice(subject)
    verb = random.choice(verbs)
    object = random.choice(object)
    return subject, verb, object
def is_meaningful(meaningful_sentences):
    stop = False
    while stop is False:
        subject_result, verb_result, object_result = generate_sentences(subject, verbs, object)
        sentence = subject_result + " " + verb_result + " " + object_result
        print(sentence)
        write_to_file(sentence)
        time.sleep(1)
        if sentence.lower() in meaningful_sentences:
            print(stop)
            stop = True
            return sentence.lower()
def write_to_file(sentence):
    with open("written_sentences.txt",'a')as file:
        file.writelines(sentence + "\n")
def main():
    subject_result, verb_result, object_result = generate_sentences(subject, verbs, object)
    sentence = subject_result + " " + verb_result + " " + object_result
    print(f"The generated sentences is: {sentence}")
    #result = is_meaningful(sentence)
    #print(result)
    if is_meaningful(meaningful_sentences):
        print("The sentence is meaningful")
    else:
        print("The sentence is not meaningful")


if __name__ == "__main__":
    main()