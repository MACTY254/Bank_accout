# This program generates random numbers with their frequencies
import random
def random_num_list():
    random_list = [random.randint(1,10) for _ in range(1, 100)]
    return random_list
def create_dictionary(random_list):
    key_lists = set(random_list)
    frequency_dic = {}
    for key in key_lists:
        frequency_dic[key] = random_list.count(key)
    return frequency_dic
if __name__ == "__main__":
    mylist = random_num_list()
    print(mylist)
    my_dictionary = create_dictionary(mylist)
    print(my_dictionary)
    my_keys =  list(my_dictionary.keys())
    my_keys.sort()
    result = {key:my_dictionary[key] for key in my_keys}
    print(f"The sorted dictionary is :{result}")
        
    