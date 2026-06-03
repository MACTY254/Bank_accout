#This program checks leap years
#It accepts input of years to begin and to end with
#It then checks the leap years within the range of the given years
print("This program shows leap and none leap years")
start_year=int(input("Enter the starting year:\t"))
end_year=int(input("Enter the year upto:\t"))
print("year \t is leap year?")
print("..............................")
for year in range(start_year,end_year):
    if year % 100 == 0 and year % 400 == 0:
        print(f"{year} \t yes, is a leap year")
    elif year % 100 != 0 and year % 4 == 0:
        print(f"{year} \t yes, is a leap year")
    else:
        print(f"{year} \t no, is not a leap year")
