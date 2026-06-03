#This program demonstrates the use of sentinel
#Ask the user to enter a series of positive numbers and  the program ends if the user enters a negative
#If the user enters 0, it displays yheir total sum
total_sum = 0
number = int(input("Enter a series of positive numbers\t"))
while number > 0:
    total_sum += number
    number = int(input("Enter a series of positive numbers\t"))
print(f"The total sum is {total_sum}")

