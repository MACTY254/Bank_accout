#This program demonstrates whether month**day == year
#Assign value from the user of the month variable
#Assign value from the user of the day variable
#Assign value from the user of the year variable
# The user get to know if the date is magic or not magic
month=int(input("Enter the month(in numeric form): "))
day=int(input("Enter the number of  day: "))
year=int(input("Enter  a two-digit year: "))
if month*day==year:
    print("The date is magic")
else:
    print("The date is not magic")

