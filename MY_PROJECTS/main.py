'''print("Hello world")

#variables
age = 25
name = "Mary"

print(age)

print(name)

# Data types
# 1. integers
weight = 67
# 2. Strings
my_name = "Nancy"
height = 160.5
# 3. Float
weight1 = 67.50
# 4. Boolean
is_boy = True
is_false = False

# User Input
weight2 = input("What is your weight? ")
name2 = input("What is you name? ")

print(weight2, name2)
# Concatination
print("My name is" + name2 + " " "and i weigh" + weight2 + "Kgs")
print(f"My name is {name2} and I weigh {weight2} Kgs")

# Type conversion
num1 = input("Enter your first number ") # 23 assumption
num2 = input("Enter your second number ") # 34 assumption
sum = int(num1) + int(num2)
print(f"The sum is: {sum}")

# Students Marks
marks1 = float(input("Enter marks 1: "))
marks2 = float(input("Enter marks 2: "))
marks3 = float(input("Enter marks 3: "))
marks4 = float(input("Enter marks 4: "))
marks5 = float(input("Enter marks 5: "))
# Add the marks
totals = marks1 + marks2 + marks3 + marks4 + marks5
print(f"Student totats are: {totals}")


# This program accepts two integers numnbers form the user and calculate their product
num1 = int(input("Ask the user to enter first integer: "))
num2 = int(input("Ask the user to enter second integer: "))
product= num1 * num2
print(f"The product is: {product}")


# This program takes 3 names as input from the user
name1 = input("Enter your name: ")
name2 = input("Enter your name: ")
name3 = input("Enter your name: ")
print(f"The three names are: {name1, name2, name3}")


# This program asks the user to enter their two names
first_name = input("Enter your first name: ")
second_name = input("Enter your second name: ")
print(f"Hello {first_name} {second_name} ")


# This program asks the user to enter their age and converts the input to integer
age = int(input("Enter your age: "))
next_year_age = age + 1
print(f"Your next year age will be: {next_year_age} years old")


# This program creates variables
name = input("Enter your name: ")
age = int(input("Enter your age: "))
programming_language = input("My favourite programming language is: ")
print(f"Your name is: {name} and your age is {age} rears old, my favorite programing language is {programming_language}")

#Users input
year_of_birth = int(input("What is your current year of birth: "))
current_year = int(input("Enter the current year: "))
age = current_year - year_of_birth
print(f"Your age is: {age}")
'''
# This programs takes users input for weight in kg and converts to float
weight = float(input("Enter your your weight in Kg: "))
weight_in_grams = weight * 1000
print(f"Your weight in grams is: {weight_in_grams}")

