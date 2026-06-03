#This program demonstrates use of in operator
def search_name():
    names = ["Ann", "James", "Mark", "John", "Mary", "George"]
    search_word = input("Enter name to search\t")
    if search_word in names:
        print(f"{search_word} was found in the list")
    else:
        print(f"{search_word} was not found on the list")
if __name__ == "__main__":
    search_name()