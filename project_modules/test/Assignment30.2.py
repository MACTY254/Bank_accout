#This program generates random numbers and asks the user to guess what the number is
import random
secret_number = random.randint(1, 100)
def guess_number():
    guess = int(input("Guess a number between 1 and 100:\t"))
    if guess > secret_number:
        print("Too high, try again")
    elif guess < secret_number:
        print("Too low, try again")
    else:
        print("Congratulations you have guess the correct number")
guess_number()

