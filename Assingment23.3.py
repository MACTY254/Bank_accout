#This program uses a function to project tution fee per semister for the next five years
#Ask the user to enter tution fee
#Ask the user to enter the annual increase rate
def tution_calculator():
    tution = 8000
    annual_increase_rate = 0.03
    years = 5
    print("Projected tution for the next five years\t ")
#A loop through the five years
    for year in range(1, years + 1):
        tution += (tution * annual_increase_rate)
        print(f"Year {year}:{tution:.2f} ")
#call the function
tution_calculator()



