#This program demontrates different build in methods for lists
def list_append():
    #This function apends a new item in a list
    names = ['Mary', 'Jesse', 'George', 'Mercy', 'Sam']
    print(f"Original list: {names}")
    new_name = input("Enter new name to be added ")
    names.append(new_name)
    print(f"New list: {names}")
    return names

def list_index():
    #This function can print the index of an item
    #Additionally it can be used to change an item at a given index of a list
    name = input("Enter name to be retrived ")
    names = ['Mary', 'Jesse', 'George', 'Mercy', 'Sam']
    printed_index = names.index(name)
    print(f"The retrived index is {printed_index}")
    print(f"Changing the value stored in index {printed_index}")
    new_name = input("Enter new name ")
    names[printed_index] = new_name
    print(f"New list is {names}")
def list_insert():
    #This function inserts an item at a specified index
    names = ['Mary', 'Jesse', 'George', 'Mercy', 'Sam']
    new_name = input("Enter new name ")
    names.insert(3, new_name)
    print(f"The new list is {names}")


    
if __name__ == "__main__":
    #list_append()
    #list_index()
    list_insert()
