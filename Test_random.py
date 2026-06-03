#This program demonstrates use of random number
import random
def random_number_ditector():
    for numb in range(1,101):
        value = random.randint(1,100)
        if value % 2 == 0:
            print(f"{value}\tBINGO!")
        else:
            print(value)
def main():
    random_number_ditector()
main()