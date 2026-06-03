#This program creates a dictionary containing countries as keys and their capital as values
import random
def name_countries():
    # Dictionaries of countries and their capital
    countries = {"Kenya": "Nairobi", "Uganda": "Kampala", "Tanzania": "Dodoma", "Nigeria": "Abuja", "Ghana": "Accra", "Egypt": "Cairo", "South Africa": "Pretoria"}
    # Initialize the counters to zero
    correct = 0
    incorrect = 0
    # Get a list of countries
    country_list = list(countries.keys())
    print("Welcome to country naming capital city quiz")
    print("....................")
    country_check = []
    for i in range(5):
        country = random.choice(country_list) 
        while country not in country_check:
            capital = input(f"What is the capital of: {country} ")
            country_check.append(country)
            if capital == countries[country]:
                print("Correct")
                correct += 1
            else:
                print("Wrong")
    #Diplay the final score
    print("Quiz completed")
    print(f"Correct answers are {correct}")
    print(f"Incorrect answers are {incorrect}")
if __name__ == "__main__":
    name_countries()

