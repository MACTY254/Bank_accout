#This program creates a list and returns a list called names
def create_list():
    #names = ['John', 'Jane','Njeri','Martin', 'Kim', 'George', 'Melanie']
    names = []
    controler = input("Do you want to enter a name? Enter y else enter any other character to stop ")

    while controler == 'y':
        name = input("Enter a name ")
        names.append(name)
        controler = input("Do you want to enter a name? Enter y else enter any other character to stop ")
    return names
def sort_names(name_list):
    print(f"Unsorted list is {name_list}")
    print(f"The sorted list is {name_list.sort()}")
    return name_list.sort()
#This program appends new  item in a name list
def append_names(name_list):
    print(f"Oiginal list: {name_list} ")
    for i in range(2):
        new_name = input("Enter new name to be added ")
        name_list.append(new_name)
    print(f"New list: {name_list} ")
    return name_list
def swap_names(name_list):
    search_name = input ("Enter name to swap ")
    print(f"Original list is {name_list}")
    if search_name in name_list:
        #Get the index of the search name
        index_value = name_list.index(search_name)
        swaped_name = input("Enter a name to swap ")
        name_list[index_value] = swaped_name
        print(f"The new list with swaped name is {name_list}")
    else:
        print("The entered name is not in the list ")
    return name_list
def remove_name(name_list):
    print(f"The original list is {name_list}")
    print("Removing John from the list")
    name_list.remove('John')
    print(f"The new list is {name_list}")
    return name_list
if __name__ == "__main__":
    name_list = create_list()
    sort_names(name_list)
    append_names(name_list)
    swap_names(name_list)
    remove_name(name_list)





    









