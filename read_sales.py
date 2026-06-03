#This program reads all the values in the sales.txt file
def main():
    #Open the file in read mode
    sales_file = open("sales.txt",'r')
    #Read the first number from the file but don't convert the number yet.we still need the test for empty string
    line = sales_file.readline()
    #As long as the empty sting is not returned from the read line continue processing
    while line != "":
        #convert line into a float
        float = (line)   
        print(f"{amount:.2f}")
        line = sales_file.readline()
    sales_file.close()
if __name__ =="__main__":
    main()