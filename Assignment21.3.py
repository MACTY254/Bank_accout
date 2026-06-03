#This program represents a sleep debt calculator
#Ask the user to enter how many hours he or she has slept each day
#total_hours_of_sleep += hours
#sleep debt = ideal_sleep - total_sleep
DAYS = 7
DESIRED_SLEEP = 8
total_sleep = 0
for day in range(1 , DAYS + 1):
    hours = float(input("Enter the number of hours slept in a day\t"))
    total_sleep += hours
ideal_sleep = DAYS * DESIRED_SLEEP
#Calculate sleep debt
sleep_debt = ideal_sleep - total_sleep
if sleep_debt > 0:
    print(f"You have a sleep debt{sleep_debt:.1f} hours")
else:
    print("You are lucky! You don't have any sleep debt")
