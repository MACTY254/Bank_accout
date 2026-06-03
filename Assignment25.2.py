#This is a function that asks the user to enter his or her first name
def get_first_name():
    first_name = input("Enter your first name: ")
    return first_name
def main():
    name = get_first_name()
    print(f"The first name is {name}")
main()