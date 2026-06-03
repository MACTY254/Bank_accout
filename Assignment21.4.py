#This program uses a loop to display number of calories bunrned
#calories_per_minute = 4.2
#create a minute list
#calories_burned = minute * calories_per_minute
calories_burned_per_minute = 4.2
#minute_list = [10,15,20,25,30]

print("Minutes\tCalories Burned")
print("......................")
for minutes in range(10,31,5):
    calories_burned_per_minute *= minutes
    print(f"{minutes}\t{calories_burned_per_minute:.2f}")
print("....................")

