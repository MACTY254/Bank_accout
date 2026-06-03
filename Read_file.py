#This program reads filrs from the desktop
def write_file():
    input_file = open(r"C:\Users\user\OneDrive\Desktop\Testfiles\text.txt", 'w')
    data = input("Enter any information\t")
    input_file.write(data)
    input_file.close()
def read_file():
    input_file = open(r"C:\Users\user\OneDrive\Desktop\Testfiles\text.txt", 'r')
    file_content =input_file.read()
    print(file_content)
    input_file.close()

if __name__ == "__main__":
    write_file()
    read_file()