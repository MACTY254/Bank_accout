#This program generates seven digit lottery number
import random
def generate_lottery_numbers():
    #Create an empty list to store the numbers
    lottery_numbers = []
    #Generate 7 random numbers between 0 and 9
    for _ in range(7):
        number = random.randint(0, 9)
        lottery_numbers.append(str(number))
    #Join a list into a single string
    lottery_numbers_str = ''.join(lottery_numbers)
    print(f"Your lottery number is: {lottery_numbers_str}")
if __name__ == "__main__":
    generate_lottery_numbers()
    


