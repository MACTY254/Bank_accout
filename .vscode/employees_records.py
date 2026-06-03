# This program holds employee data.
import pickle
from employee_class import Employee

def display_employee(employee):
    # Display the employee's data.
    print('Here is the employee data:')
    print(f'Name: {employee.get_name()}')
    print(f'ID Number: {employee.get_id_number()}')
    print(f'Department: {employee.get_department()}')
    print(f'Title: {employee.get_title()}')
    print("- " * 10)
    # create an employee object
    
def main():
    #Creating employee object.
    emp1 = Employee('Tim Kelly', 1234567, 'Finance', 'Accountant')
    emp2 = Employee('Terry Kimani', 324567, 'IT', 'Programmer')
    emp3 = Employee('John Njue', 1268867, 'Human Resource', 'HR Manager')
    
    # Display the header.
    print('Employee Data')
    print("- " * 10)

    # Display employee data.
    display_employee(emp1)
    display_employee(emp2)
    display_employee(emp3)
# Call the main function.
if __name__ == '__main__':
    main()
