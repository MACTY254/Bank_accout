#This program generates random numbers and puts them in a file
import random
def num_generator():
    input_file = open(r"even_numbers.txt", "w")
    count = 0
    while count < 100:
        num = random.randint(1,500)
        if num % 2 == 0:
            input_file.write(str(num) + "\n")  
            count += 1
    input_file.close()
if __name__=="__main__":
    num_generator()      
