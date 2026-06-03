#This program requests the user to enter weights 
#If the user enters 0 the program displays the total sum of weight
total_weight = 0
weight = float(input("Enter the weight of a patient or 0 to end the pogram\t"))
while weight != 0:
    total_weight += weight
    weight = float(input("Enter the weight of a patient or 0 to end the pogram\t"))
print(f"The total weight is {total_weight}")    