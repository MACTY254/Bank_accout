#This program gets the employee data from the user and saves it in employee.txt file
def main():
    #Get number of employee record to create
    num_emps = int(input("How many employee records do you want to create: "))
    #Open a file in write mode
    emps_file = open("employee.txt","w")
    #Get each employee data and writes them to a file
    for count in range(1, num_emps + 1):
        #Get data from an employee
        print(f"Enter data for an employee #{count} ")
        name = input("Name: ")
        id_num = input("ID Number: ")
        dept = input("Depertment: ")
        #Write data as a record in the file
        emps_file.write(f" {name} \n")
        emps_file.write(f" {id_num} \n")
        emps_file.write(f" {dept} \n")
        #display a blank line
        print()
    #close the file
    emps_file.close()
    print("Employee records are written in employee.txt file")
#Call the main function
if __name__ == "__main__":
    main()  

