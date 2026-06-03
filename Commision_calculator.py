#This program calculates commosion
keep_going = 'y'
while keep_going == 'y':
    sales =float(input("Enter amount of sale:\t"))
    commission_rate=float(input("Enter the commission rate:\t"))
    commision=sales*commission_rate
    print(f"The commission is{commision:,.2f}")
    #keep_going=input("Do you want to calculate anonther commission(Enter y fo yes)")
