#This function returns multiple values
def get_name():
    first_name = input("Enter first name\t")
    second_name = input("Enter second name\t")
    return first_name, second_name
def main():
    second_name, first_name = get_name()
    print(f"{first_name} {second_name}")
main()




