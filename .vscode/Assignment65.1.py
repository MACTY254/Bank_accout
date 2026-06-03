# This program stores employee objects in a dictionary and uses employee ID numbers as key.
import pickle
from employee_class import Employee
FILENAME = 'employee_records.dat'
def load_employees():
    try:
        with open(FILENAME, 'rb') as file:
            return pickle.load(file)
    except FileNotFoundError:
        return {}
    
LOOK_UP = 1
ADD = 2
CHANGE = 3
DELETE = 4
QUIT = 5
def main():
    employee = load_employees()
    choice = 0
    # keep looping until user chooses Quit
    while choice != QUIT:
        choice = get_menu_choice()

        if choice == LOOK_UP:
            look_up(employee)
        elif choice == ADD:
            add(employee)
        elif choice == CHANGE:
            change(employee)
        elif choice == DELETE:
            delete(employee)
        elif choice == QUIT:
            print("Exiting program... Goodbye!")
        else:
            print("Invalid choice. Please try again.")
def get_menu_choice():
    print("\n----- Employee Management System -----")
    print("1. Look up an employee")
    print("2. Add a new employee")
    print("3. Change an existing employee")
    print("4. Delete an employee")
    print("5. Quit the program")
    
    try:
        choice = int(input("\nEnter your choice: "))
        if choice < LOOK_UP or choice > QUIT:
            print("Please select a valid option (1-5).")
        return choice
    except ValueError:
        print("Invalid input. Please enter a number.")
        return 0

def look_up(employees):
    id_num = input("Enter the employee ID: ")
    # Check if ID exists in dictionary
    if id_num in employees:
        print("\nEmployee Found:")
        print(employees[id_num])
    else:
        print("That ID was not found.")

def add(employees):
    name = input("Enter name: ")
    id_num = input("Enter ID number: ")
    dept = input("Enter department: ")
    title = input("Enter job title: ")

    # Create new object and add to dictionary
    if id_num not in employees:
        entry = Employee(name, id_num, dept, title)
        employees[id_num] = entry
        print("Employee record added successfully.")
    else:
        print("That ID already exists!")

def change(employees):
    id_num = input("Enter the employee ID to change: ")
    
    if id_num in employees:
        print("Enter the new data:")
        name = input("New name: ")
        dept = input("New department: ")
        title = input("New job title: ")

        # Update the object attributes
        entry = Employee(name, id_num, dept, title)
        employees[id_num] = entry
        print("Employee record updated.")
    else:
        print("That ID was not found.")

def delete(employees):
    id_num = input("Enter the employee ID to delete: ")
    
    if id_num in employees:
        del employees[id_num]
        print("Employee record deleted.")
    else:
        print("That ID was not found.")
        
    
# Call the main function.
if __name__ == '__main__':
    main()