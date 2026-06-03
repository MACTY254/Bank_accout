#This program uses a loop to read all values in the sales.txt file
def main():
    #Open the file sales.txt
    sales_file = open("sales.txt",'r')
    #Read lines from the file
    for line in sales_file:
        #Convert line to a float
        amount = int(line)
        #Format and display the line
        print (f"{amount:.2f}")
        #Close the file
    sales_file.close()
if __name__ =="__main__":
    main()
