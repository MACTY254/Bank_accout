#This program accepts a function and return the value
def max(a, b):
    if a > b:
        return a
    else:
        return b
#Ask the user to enter two integer values
num1 = int(input("Enter the first integer:\t"))
num2 = int(input("Enter the second integer:\t"))
#Dislay results
greater = max(num1, num2)
print(f"The values {num1} and {num2} were provided and {greater} is greatest")

