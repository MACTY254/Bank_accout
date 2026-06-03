#This program asks the user to enter the distance in kilometers the distance in miles
def get_kilometers():
    #Ask the user to enter the distance in kilometers
    kilometers = float(input("Enter the distance in kilometrers\t"))
    return kilometers
def convert_to_miles(kilometers):
    #Convert kilometers to miles
    miles = kilometers * 0.6214
    return miles
def results(kilometer,mile):
    print(f"{kilometer} kilometers is equal to {mile:.2f} miles")
def main():
    kilometers = get_kilometers()
    miles = convert_to_miles(kilometers)
    results(kilometers ,miles)
#Call the function main
main()

