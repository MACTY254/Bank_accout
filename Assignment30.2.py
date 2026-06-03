#This program generates random numbers and asks the user to guess what the number is
import random
global count
count = 0
def guess_number(guess, secret_number):
    if guess == 0:
        return
    elif guess > secret_number:
        count = counter()
        print(f"Too high, try again. Your guess count is {count}")
        play()
    elif guess < secret_number:
        count = counter()
        print(f"Too low, try again. Your guess count is {count}")
        play()
    else:
        count = counter()
        print(f"Congratulations you have guess the correct number. Your guess count is {count}")
        play()

def play():
    guess = int(input("Guess a number between 1 and 100 or 0 to exit the program:\t"))
    secret_number = random.randint(1, 3)
    guess_number(guess, secret_number)

def counter():
    global count
    count += 1
    return count

play()

