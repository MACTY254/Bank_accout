#This program demonstrates nested decision structure
MIN_SALARY=30000
MIN_YEARS_ON_JOB=2
salary=float(input("enter the annual salary for employee"))
years_on_job=int(input("enter the number of years on job"))
'''
if salary >= MIN_SALARY:
    if years_on_job >= MIN_YEARS_ON_JOB:
        print("This customer qualifies for a loan")
    else:
        print("You need to have worked for more than two years")
else:
    print("You need to earn more than thirty thousand per year")
'''
if salary >= MIN_SALARY and years_on_job >= 2:
    print("This customer qualifies for a loan")
else:
    print("You don't qualify for a loan")
    