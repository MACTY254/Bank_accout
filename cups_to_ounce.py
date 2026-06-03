#This program converts cups to fluid ounces
def main():
    #display intro screen
    intro()
    #Get the number of cups
    cup_needed = int(input("Enter the number of cups\t"))
    #Convert the cups to ounces
    cups_to_ounces(cup_needed)
#The function displays an introductory screen 
def intro():
    print("This program converts measurements in cups to fluid ounces")
    print("1 cup = 8 fluid ounces")
    print()
#The cups to ounces function accepts the number of cups and displays the equivalent number to ounces
def cups_to_ounces (cup_needed):
    ounces = cup_needed * 8
    print(f"That converts to {ounces} ounces")
#Call the main function
main()
