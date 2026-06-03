#This program displays content of a file
def file_reader():
    try:
        file_name = input("Eter name of the file\t")
        memory_file = open(file_name, "r")
        line_number = 1
        for numb in memory_file:
            print(f"{line_number}: {numb.rstrip("\n")}")
            line_number += 1
        memory_file.close()
    except Exception as error:
        print(error)
if __name__ =="__main__":
    file_reader()


    