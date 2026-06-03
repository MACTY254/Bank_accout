#This program gets the employee data from the user and saves it in employee.txt file
def main():
    #Open a file in read mode
    emps_file = open("employee.txt","r")
    #Read the first line from the file
    name = emps_file.readline()
    #if a file was read countinue processing
    while name != "":
        #Read the ID number field
        id_num = emps_file.readline()
        #Read the depertment field
        dept = emps_file.readline()
        #Strip new lines from it
        name = name.rstrip("\n")
        id_num =id_num.rstrip("\n")
        dept = dept.rstrip("\n")
        #Display the record
        print(f"Name: {name} \n")
        print(f"ID {id_num} \n")
        print(f"Dept {dept} \n")
        print()
        #Read the name field of the next record
        name = emps_file.readline()
    #Close the file
    emps_file.close()
#Call the main function
if __name__ == "__main__":
    main()  