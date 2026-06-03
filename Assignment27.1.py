#This program calculates property tax
def calculate_property_tax():
    #Ask the user to enter the actual value of the property
    actual_value = int(input("Enter the actual value of the property (in sh):\t"))
    #Calculate the assessment value whic is 60% of actual value
    assessment_value = actual_value * 0.60
    #Calculate property tax which is 72 per sh 100 assessment value
    property_tax = (assessment_value / 100) * 72
    #Display results
    print(f"Assessment value:sh {assessment_value:.2f} ")
    print(f"Property tax: sh{property_tax:.2f}")
def main():
    calculate_property_tax()
main()

