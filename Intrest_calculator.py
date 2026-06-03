#This program calculates future values of a compound intrest
future_value = float(input("Enter future_value to be earned: "))
#Get future_value and convert it to float
intrest_rate = float(input("Enter the intrest_rate: "))
#Get the intrest_rate
num_years= int(input("Enter the number of years: "))
deposit=future_value / (1 + intrest_rate/100)**num_years
print(f"To earn {future_value} in  {num_years} years, you will need to deposit {deposit:.2f} today")