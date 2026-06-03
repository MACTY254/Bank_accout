#This program adds number of weights enter by the user
MAX = 5
#Maximum number of weights to add
total_weight = 0.0
print("This program calculates sum of weights entered by the user")
for weight in range(MAX):
    person_weight = float(input("Enter the weight of a person"))
    total_weight += person_weight
print(f"The total weight of people is {total_weight}")    