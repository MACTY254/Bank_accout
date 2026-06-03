#Ocean level calculator
#Set rise_per_year
#Set years
#For year from 1 to 25: calculate the total rise = rise_per_year * year
#Display year and total rise
rise_per_year = 1.6
level = 0
years = 25
print("Year\tRise (mm)")
print("....................")
for year in range(1,years + 1):
    level += rise_per_year
    print(f"{year}\t{level:.2f}")
print("....................")
