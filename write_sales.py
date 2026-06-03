#This program prompts the user for sales amount and writes those amoumts in the sales.txt file
def main():
    num_days = int(input("For how many days do you have sales?" ))
    #Open a ne file
    sales_files = open("sales.txt",'w')
    #Get the amount of sales and writes it to the file
    for count in range(1, num_days +1):
        #Get sales for the day
        sales = float(input(f"Enter the sales for the day{count}: "))
        #write the sales amount to the file
        sales_files.write(f"{sales} \n")
    sales_files.close()
#Call the function
if __name__ =="__main__":
    main()

