#This program uses a function called random magic to generate a random integer number
import random
def random_magic():
    #Generate a random integer
    number = random.randint(1,20)
    result = number * 10
    print(f"Generated integer number {number} result {result}")
    if result == 100:
        print("BINGO! You have unlock a lucky number")
    else:
        print("Sorry, please try again")
random_magic()


    
