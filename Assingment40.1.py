#This program uses a function called random_numbers and returns a list of 200 random numbers between 100 and 500
#Use a loop to create the list
import random

def random_numbers():
    numbers = []
    for _ in range(200):
        num = random.randint(100, 500)
        numbers.append(num)
    return numbers
def pull_numbers(numbers):
    try:
        value = numbers[100]
        print(value)
        result = value * 20
        print(f"{result}: Result")
    except IndexError:
        print('Error: The list does not contain atleast 101 elements')
def tail_numbers(numbers):
    tail = numbers[-10:]
    sorted_tail = sorted(tail)
    print(f"The original list is {tail}")
    print(f"The sorted list: {sorted_tail}")
#Call the main function
if __name__ == "__main__":
    numbers = random_numbers()
    pull_numbers(numbers)
    tail_numbers(numbers)









