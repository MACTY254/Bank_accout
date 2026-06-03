#This program shows object weight in kilograms and in newtons
#Ask the user to enter the mass of the object
#Calculate the weight using the formula: weight = mass*9.8
#if weight > 500 , the object is too heavy
#elif weight < 100, the object is too light
#else display "object weight is {weight} newtons"
mass=float(input("Enter the mass of object in kilograms: "))
weight = mass*9.8
if weight > 500:
    print(f"The object weight is {weight:.2f} newtons.The object is too heavy")
elif weight < 100:
    print(f"The object weight is {weight:.2f} newtons.sThe object is too light")
else:
    print(f"The object weight is {weight:.2f} newtons")