#This program imports random numbers and keeps how many are odd and even
import random
global odd_counter, even_count
odd_counter = 0
even_count = 0
def main():
    global odd_counter, even_count
    for _ in range(1, 101):
        number = random.randint(1,100)
        print(number)
        if number % 2 == 0:
            even_count += 1
        else:
            odd_counter += 1
    print(f"Total even numbers {even_count} and total odd numbers {odd_counter}")
main()
