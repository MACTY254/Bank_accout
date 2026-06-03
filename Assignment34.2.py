#This program generstes set of even random numbers, odd random numbers and only numbers divisible by 7
#Create a file named winning_numbers.txt
#Generate first set of even random numbers between 1 and 500
#if number % 2 == 0:
#Write the number in the file
#Generate set of odd numbers between 1 and 500
#if number % 2 != 0
#Write the number in the file
#Generate numbers that are only divisible by seven
#if number % 7 == 0
#Write the number in the file
#Close the file
import random
def generate_even_numbers(file):
    try:
        file.write("Set 1 - Even numbers: \n")
        for _ in range(100):
            number = random.randint(1, 501)
            if number % 2 == 0:
                file.write(str(number) + "\n")
    except Exception as error:
        print(error)
def generate_odd_numbers(file):
    try:
        file.write("Set 2 - Odd numbers:\n")
        for _ in range(100):
            number = random.randint(1, 501)
            if number % 2 != 0:
                file.write(str(number) + "\n")
    except Exception as error:
        print(error)
def generate_divisible_by_7(file):
    try:
        file.write("Set 3 - numbers that are only divisible by 7:\n")
        for _ in range(100):
            number = random.randint(1, 501)
            if number % 7 == 0:
                file.write(str(number) + "\n")
    except Exception as error:
        print(error)
if __name__ == "__main__":
    '''
    file = open("numbers.txt", 'w')
    generate_even_numbers(file)
    generate_odd_numbers(file)
    generate_divisible_by_7(file)
    file.close()
    '''
    with open("number.txt", 'w') as file:
        generate_even_numbers(file)
        generate_odd_numbers(file)
        generate_divisible_by_7(file)
        