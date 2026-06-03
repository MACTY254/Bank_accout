def main():
    #Call the mhe monthly_expenses function
    #result = monthly_expensenses()
    # Call the total_monthly_expenses function
    # total_monthly_cost(loan_payment,insurance,petrol,oil,tires,maintenance)
    result = monthly_expenses()
    print(f"Total annual car expenses:{result}")
def monthly_expenses():
    annual_cost = 0
    for month in range(1,13):
        print("Enter the monthly car expenses:\t")
        loan_payment = int(input("Loan payment:\t"))
        insurance = int(input("Insurance payment:\t"))
        petrol = int(input("Petrol payment:\t"))
        oil = int(input("Oil payment:\t"))
        tires = int(input("Tires payment: "))
        maintenance = int(input("Maintenance payment: "))
        total_month_expense = get_monthly_expense(loan_payment, insurance, petrol, oil, tires, maintenance)
        print(f"The monthly cost for month {month} is {total_month_expense}")
        annual_cost += total_month_expense
    return annual_cost
def get_monthly_expense(loan_payment, insurance, petrol, oil, tires, maintenance):
    totals = (loan_payment + insurance + petrol + oil + tires + maintenance)
    return totals
main()




        

