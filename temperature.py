#This program checks entered temperature
room_temperature=int(input("enter room temperature: "))
if room_temperature >= 20 or room_temperature <= 40:
    print("This temperature is in safe zone")
else:
    print("Unsafe temperature")
