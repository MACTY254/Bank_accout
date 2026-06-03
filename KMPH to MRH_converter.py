#
#
#1km == 0.6214 miles
# This program shows speed in KMPH and MPH
print(".............")
print("KMPH\t MPH")
print("..............")
START_VALUE = 0
END_VALUE = 180
INCREMENT_VALUE = 10
CONVERSION_VALUE = 0.6214
for kilometer in range(START_VALUE,END_VALUE,INCREMENT_VALUE):
    miles_per_hour = kilometer*CONVERSION_VALUE
    print(f"{kilometer}\t {miles_per_hour: .2f}")
print("..............")

