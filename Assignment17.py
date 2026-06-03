#This shows if a year is a leap year
#Ask the user to enter the year
#if year is divisible by 100 it must also be divisible by 400 to be a leap year
#if year is not divisible by 100 it is a leap year only if it is divisible by 4
#display number of days in February
year=int(input("Enter the year: "))
if year % 100 == 0:
    if year % 400 == 0:
        print(f"February in the year{year} has 29 days.It is a leap year")
    else:
        print("The year is not leap year")
else:
    #if year is not divisible by 100 it is a leap year only if it is divisible by 4
    if year % 100 != 0:
        if year % 4 == 0:
            print(f"February in the year{year} has 29 days.It is a leap year")       
        else:
             print("The year is not leap year")