#This program shows table of distances in miles and their equivalent distances in kilometers
#It shows a table in miles and their equivalent distance in kilometers
#It uses an increment value of 10
#1 mile == 1.60934 kilometers
print("Table of distance in miles and their equivalent distance in kilometer")
print("............")
print("miles \t kilometers ")
print("............")
START_VALUE = 0
END_VALUE = 80
INCREMENT_VALUE = 10
CONVERSION_VALUE = 1.60934
for miles in range(START_VALUE, END_VALUE+10,INCREMENT_VALUE):
    kilometers = miles * CONVERSION_VALUE
    print(f"{miles} \t {kilometers:.2f}")
print("...........")




