#This program detects wherther the key 'James' exists in a dictonary
def main():
    dictionary = {"James": "Teacher", "Mary": "Engineer", "John":"Data analyst"}
    if "James" in dictionary:
        print("James exists in the dictionary")
        print("Value associated with 'James': ",dictionary['James'])
    else:
        print("The key 'James is not found in the dictionary")
if __name__ == "__main__":
    main()
