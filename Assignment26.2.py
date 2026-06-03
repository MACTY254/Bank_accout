#This program uses randrange function to genarate 20 random number
import random
def get_prime():
    for number in range(1,21):
        number = random.randrange(10)
    print(f"Generated {number}...Testing for prime")
        #divide upto the squareroot of the random number
    if number % number == 0:
        break # skip even number       
        print (f"{number} is PRIME")
def main():
    get_prime()
main()

    

    
            
