#This program demonstrates use of not operator
room_temperature=int(input("Enter room temperature: "))
if not(room_temperature > 20):
    print("This temperature is in safe zone")
else:
    print("This temperature is in unsafe zone")
    