#This program reads data from a file
def read_file():
    in_file = open("winning_numbers.txt","r")
    output = in_file.read()
    print(output)
    in_file.close()
    #Test read data
    for line in output:
        line_value = line
        break
    print(line_value)
    print(int(line_value) +1)
    print(int(line_value.rstrip("\n")) +1)
if __name__ =="__main__":
    read_file()

