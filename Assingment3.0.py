#This program asks the user to ener month as a number
month =int(input("Enter the number of the month: "))
if 1 <=month <= 3:
    print("The month is in the fist quarter")
elif 4 <= month <= 6:
    print("The month is in the second quarter")
elif 7 <= month <= 9:
    print("The month is in the third quarter ")
elif 10 <= month <= 12:
    print("The month is in the fourth quarter")
else:
    print("error")