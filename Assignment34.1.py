#This program opens an output file name and uses a loop to write numbers 1 through 100 to the file
#For every number from 1 through 100 write the number to the file
#Close the file

def write_numbers_to_a_file():
    file = open("number_list.txt","w")
    for number in range(1,101):
        file.write(str(number) + "\n")
    file.close()
def read_numbers_from_file():
    file = open("number_list.txt","r")
    for numb in file:
        print(numb.rstrip("\n"))
    file.close()
def add_numbers_from_file():
    file = open("number_list.txt","r")
    total = 0
    for numb in file:
        total += int(numb.rstrip("\n"))
    print(f"The total is {total}")
    file.close()



if __name__ == "__main__":
    write_numbers_to_a_file()
    read_numbers_from_file()
    add_numbers_from_file()