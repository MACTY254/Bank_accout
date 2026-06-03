#This program shows the speed a vehicle in mph and number of hours travelled
#Ask the user to enter the speed of the vehicle in mph
#Ask the user to enter number of hours  the vehicle has travelled
speed = float(input("Enter the speed of the vehicle in mph\t"))
hours = int(input("Enter the number of hours the vehicle has travelled\t"))
print("Hours\t Distance Travelled")
print(".................")
#Loop through each hour and calculate the distance
for hour in range(1,hours + 1):
    distance = speed * hour
    print(f"{hour }\t {distance:.1f}")
print("................")    



