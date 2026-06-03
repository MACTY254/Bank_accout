def list_comprehension():
    list_num = []
    for num in range(1, 11):
        list_num.append(num)
    print(list_num)
    list_num2 = [number for number in range(1, 11)]
    print(list_num2)

def longest_name():
    names = ['John', 'Josiah', 'mary', 'George', 'Dennis', 'Brian', 'Joseph', 'Peter', 'Francis', 'Mark', 'Georgiana', 'Franciscah']
    length_of_names = [len(name) for name in names]
    print(length_of_names)
    longest_name_size = max(length_of_names)
    index_of_longest = length_of_names.index(longest_name_size)
    longest_name_result = names[index_of_longest]
    print(f'The longest name is {longest_name_result}')

if __name__ == "__main__":
    #list_comprehension()
    longest_name()