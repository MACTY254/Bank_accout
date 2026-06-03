#This program calculates employees pay for hours worked
def main():
    NUM_OF_EMPLOYEES = 10
    #Create a list to hold number of  hours employees worked
    hours = [0] * NUM_OF_EMPLOYEES
    #Get hours worked by each employee
    for index in range(NUM_OF_EMPLOYEES):
        hours[index] = float(input(f"Hours worked by employee {index + 1}: "))
        #Generate the hourly paid rate
    pay_rate = float(input("Hourly pay rate: "))
    for index in range(NUM_OF_EMPLOYEES):
        standard_pay = hours[index] * pay_rate
        print(f"Standard pay for employee {index  + 1}: {standard_pay:.2f}")
#Call main function
if __name__ == "__main__":
    main()


