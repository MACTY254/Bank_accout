#This program converts seconds into hours minutes and seconds
seconds_entry=int(input("Enter number of seconds: "))
hours=(seconds_entry//3600)
#3600 seconds make 1 hour.therefor we use integer division to get hours
minutes=(seconds_entry%3600) // 60
#60 seconds make 1 minute
seconds = (seconds_entry % 3600) % 60
#Get reminder of minutes division to get remaining seconds
print(f"{seconds_entry} in hours, minutes and seconds is")
print("hours :",hours)
print("minutes:",minutes)
print("seconds:",seconds)
