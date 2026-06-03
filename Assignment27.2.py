#This program accepts an argument and returns it
def feet_to_inches(feet):
    return feet *12
def main():
    feet = int(input("Enter the number of feet:\t"))
    inches = feet_to_inches(feet)
    print(f"{feet} feet is equal to {inches} inches")
main()