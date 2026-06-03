#This program asks the user to enter the replacement cost of a building then displays the minimum amount
def insurance_calculator(replacement_cost):
    return replacement_cost * 0.8

def main():
    #Ask the user to enter the replacement cost of a building
    replacement_cost = int(input("Enter the replacement cost of the building: "))
    min_insurance = insurance_calculator(replacement_cost)
    #display results
    print(f"The user should buy atleast:{min_insurance} of the insurance")
if __name__ == "__main__":
    main()