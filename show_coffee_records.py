#This program displays a record in the coffee.txt file
def main():
    #open the file in read mode
    coffee_file = open("coffee.txt", 'r')
    #Read the first record description field
    descr = coffee_file.readline()
    #Read the rest of the file
    while descr!= '':
        #Read quanty field
        qty = float(coffee_file.readline())
        #strip a new line from the description
        descr = descr.rstrip("\n")
        #Display the record
        print (f" Description {descr} \n")
        print(f"Quantity {qty} \n")
        #Read the next description
        descr = coffee_file.readline()
    #close the file
    coffee_file.close()
#Call the main function
if __name__ =="__main__":
    main()
