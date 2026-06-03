#This program uses nested loop to collect data and calculate the average rainfall over  period of years
#Ask the user to enter the number of year
year = int(input("Enter the number of year\t"))
total_rainfall = 0
total_months = year * 12
#Ask the user to enter the inches of rainfall of that month
for year in range(1 ,year +1):
    for month in range(1,13):
        rainfall = float(input("Enter the inches of rainfall\t"))
        total_rainfall += rainfall
#Calculte the average
average_rainfall = total_rainfall /total_months
#Dispay the results
print(f"The total months is {total_months} ")
print(f"The total rainfall is {total_rainfall:.2f}")
print(f"The average rainfall per month is{average_rainfall:.2f} ")

