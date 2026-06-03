#This program asks the user to enter the total sales per month
def main():
    #Ask the user to enter the total sales
    total_sales = float(input("Enter the total sales of the month: "))
    county_tax_rate = 0.025
    state_tax_rate = 0.05
    #Calculating taxes
    county_tax = total_sales * county_tax_rate
    state_tax = total_sales * state_tax_rate
    print(f"County sales tax is : {county_tax}")
    print(f"State sales tax is : {state_tax}")
main()
