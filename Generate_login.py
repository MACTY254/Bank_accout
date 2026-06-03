# This program gets the user's first name, last name, andstudent ID number. Using this data it generates a system login name.
import logging
def main():
    # Get the user's first name, last name, and ID number.
    first = input('Enter your first name: ')
    last = input('Enter your last name: ')
    idnumber = input('Enter your student ID number: ')
    # Get the login name.
    print('Your system login name is:')
    print(logging.get_login_name(first, last, idnumber))
#Call the main function
if __name__ == "__main__":
    main()