#Ask the user to enter the number
#Perform operation
#Ask the user if he or she wants to perfom another opreration
#if yes the loop should repeat
#if no the loop should terminate
repeat ="yes"
while repeat == "yes":
    number_1 =int(input("Enter value of number 1 \t"))
    number_2=int(input("Enter value for number 2\t"))
    result=number_1 + number_2
    print("The sum is:",result)
    repeat=input("Do you want to perform another operation (yes/no)")


