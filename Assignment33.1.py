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
    file.write("Set 1 - Even numbers: \n")
    for _ in range(100):
        number = random.randint(1, 501)
        if number % 2 == 0:
            file.write(str(number) + "\n")
def generate_odd_numbers(fikkkkkle):
    file.write("Set 2 - Odd numbers:\n")
    for _ in range(100):
        number = random.randint(1, 501)
        if number % 2 != 0:
            file.write(str(number) + "\n")
def generate_divisible_by_7(file):
    file.write("Set 3 - numbers that are only divisible by 7:\n")
    for _ in range(100):
        number = random.randint(1, 501)
        if number % 7 == 0:
            file.write(str(number) + "\n")

def betting_num_generator():
    winning_num_file = open('winning_numbers.txt', 'a')
    for times_count in range(1, 4):
        if times_count == 1:
            num_count = 0
            while num_count <= 100:
                rand_num = random.randint(1, 1000)
                if rand_num % 2 == 0:
                    winning_num_file.write(str(rand_num) + "\n")
                else:
                    pass
                num_count += 1
        elif times_count == 2:
            num_count = 0
            while num_count <= 100:
                rand_num = random.randint(1, 1000)
                if rand_num % 2 != 0:
                    winning_num_file.write(str(rand_num) + "\n")
                else:
                    pass
                num_count += 1
        elif times_count == 3:
            num_count = 0
            while num_count <= 100:
                rand_num = random.randint(1, 1000)
                if rand_num % 7 == 0:
                    winning_num_file.write(str(rand_num) + "\n")
                else:
                    pass
                num_count += 1
    winning_num_file.close()
def main():
    input_file = open("winning.numbers.txt", "a")
    generate_even_numbers(input_file)
    generate_odd_numbers(input_file)
    generate_divisible_by_7(input_file)
    input_file.close()
    betting_num_generator()
main()