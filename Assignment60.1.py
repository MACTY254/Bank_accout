# This program reads contents in a text file
def build_word_index(filename):
    word_index = {}
    with open(filename,'r') as file:
        for line_number, line in enumerate(file, start=1):
            words = line.strip().split()
            for word in words:
                word = word.lower()
                if word not in word_index:
                    word_index[word] = []
    word_index[word].append(line_number)
    return word_index
def write_word_index(word_index, output_filename):
    with open(output_filename, 'w') as file:
        for word in sorted(word_index.keys()):
            line_numbers = " ,".join([str(num) for num in word_index[word]])
def main():
    input_file = 'input.txt'
    output_file = 'wordindex.txt'
    index = build_word_index(input_file)
    write_word_index(index, output_file)
    print(f"Word index has been created in {output_file}")
if __name__ == "__main__":
    main()

    
    
    
    
    
