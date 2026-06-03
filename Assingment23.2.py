#This program uses a function to print even numbers between 1 and 20
def print_even_numbers():
    for number in range(1,21):
        if number % 2 == 0:
            print(number)
#Call the function
print_even_numbers()    
