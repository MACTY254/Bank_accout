# This program get string containing person first name and  last name as seperates values
def get_name():
    # Ask the user to get first and last name
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    # Create initials
    initials = first_name[0].upper() + ". " + last_name[0].upper() + ". "
    adress_name = first_name.title() + " " + last_name.upper()
    username = first_name[0].lower() + last_name.lower()
    # Display results
    print(f"The initials are: {initials}")
    print(f"The adress name is: {adress_name}")
    print(f"The username is: {username}")
# Call the main function
if __name__ == "__main__":
    get_name()