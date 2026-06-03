#This program asks the user to enter total rainfall for each 12 months and stores them in a list
#It calculates and display the total rainfall of the year, average rainfall and highest and lowest rainfall
def total_rainfall():
    #Create an empty list
    rainfall = []
    for month in range(1,13):
        while True:
            try:
                amount = float(input("Enter the rainfall of the month: "))
                if amount < 0:
                    print("Rainfall cannot be negative please try again")
                else:
                    rainfall.append(amount)
                    break
            except ValueError:
                print("Invalid value please enter a valid value")
        #Calculate rainfall totals
    total_rainfall = sum(rainfall)
    average_rainfall = total_rainfall /12
    #Find the highest rainfall and lowest rainfall
    highest = max(rainfall)
    lowest = min(rainfall)
    #Display totals
    print("\nRainfall records")
    print(f"The total rainfall is: {total_rainfall:.2f} and the average rainfall is: {average_rainfall:.2f}")
    print(f"Highest monthly rainfall is: {highest} and lowest monthly rainfall is: {lowest}")
if __name__ == "__main__":
    total_rainfall()


