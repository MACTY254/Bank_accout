# This program reads two contents in two text files and compares them
def read_words(filename):
    with open(filename, 'r') as file:
        text = file.read().lower()
        # Convert words into lower case
        words = text.split()
        return set(words)
# Read words in both files
file1_words = read_words("file1.txt")
file2_words = read_words("file2.txt")
# unique words contained in both files
def uniques_words(words1, words2):
    return words1.union(words2)
def common_words(words1, words2):
    return words1.intersection(words2)
def words_only_in_first(words1, words2):
    return words1.difference(words2)
def words_only_in_second(words1, words2):
    return words2.difference(words1)
def not_in_both(words1, words2):
    return words1.symmetric_difference(words2)
file1 = read_words("file1.txt")
file2 = read_words("file2.txt")
print("Uniques words:", uniques_words(file1, file2))
print("Common words:", common_words(file1, file2))
print("Only in first:", words_only_in_first(file1, file2))
print("Only in second:", words_only_in_second(file1, file2))
print("Not in both:", not_in_both(file1, file2))




