#This program uses a function called pull_numbers and accepts a function random numbers as a functions
def pull_numbers(random_numbers):
    try:
        value = random_numbers[100]
        result = value * 20
        print(f"{result}: Result")
    except IndexError:
        print('Error: The list does not contain atleast 101 elements')
if __name__ == "__main__":
    pull_numbers(random_numbers)
    


