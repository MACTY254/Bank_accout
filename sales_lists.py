#The NUM_DAYS constant holds the number of days that will gather sales date for
NUM_DAYS = 5
def main():
    #Create a list to hold the sales each day
    sales = [0] * NUM_DAYS
    print("Enter the sales for each day: ")
    #Get sales for each day
    for index in range(len(sales)):
        sales [index] = float(input(f"Day # {index}"))
        #Display the values
    print("Here are the values entered: ")
    for value in sales:
        print(value)
#Call the main function
if __name__ == "__main__":
    main()