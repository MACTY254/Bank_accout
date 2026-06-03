#This programs determines if an employee will earn a bonus
#It checks on number of overtime hours worked or if the emloyee is over 50 years old
#if overtime hours > 40 or age >= 50 years old, award a bonus, else don't award a bonus

OVERTIME_HOURS = 40
EMPLOYEE_AGE_TARGET = 50
overtime_hours = float(input("Enter the number of overtime hours worked: "))
employee_age_taget= int(input("Enter the age of the employee: "))
if overtime_hours >= OVERTIME_HOURS and employee_age_taget >= EMPLOYEE_AGE_TARGET:
    print("You win a bonus")
else:
    ("You don't earn a bonus")
