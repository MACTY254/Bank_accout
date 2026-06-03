#This program uses a loop to project semester tution
#Enter the initial tution fee
#Enter the annual increase rate
tution = 8000
annual_increase_rate = 0.03
years = 5
print("Projected tution for the next 5 years\t")
#A loop through the next 5 years
for year in range(1,years + 1):
    tution += (tution* annual_increase_rate)
    print(f"Year {year}:{tution:.2f}")

