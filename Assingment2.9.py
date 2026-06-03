#This pogram asks the user to enter an integer
number = int(input("Enter the number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
#Check whether the number is even or odd
if (number % 2) == 0:
    print("Even")
else:
    print("Odd")

