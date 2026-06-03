#This program opens an output file then closes it
def odd_number_generator():
    try:
        file = open("odd_number.txt", 'w')
        for number in range(1, 1001):
            if number %2 != 0:
                file.write(str(number) + "\n")
        file.close()
    except Exception as error:
        print(error)

def display_odd_numbers():
    try:
        file = open("odd_number.txt",'r')
        for number in file:
            print(number.rstrip("\n"))
        file.close()
    except IOError:
        print("An error occured trying to read the file")
    except Exception as error:
        print(error)
def sum_of_odd_numbers():
    try:
        file = open("odd_number.txt",'r')
        total = 0
        for number in file:
            total += int(number.rstrip("\n"))
            print(f"The total is {total}")
        file.close()
    except Exception as error:
        print(error)
def odd_number_average():
    try:

        file = open("odd_number.txt",'r')
        total = 0
        counter = 0
        for number in file:
            total += int(number.rstrip("\n"))
            counter += 1
            average = total / counter
            print(f"The sum is {total} and the average is {average}")
            print(f"There were {counter} number of odd numbers")
        file.close()
    except Exception as error:
        print(error)
if __name__ == "__main__":
    #odd_number_generator()
    display_odd_numbers()
    #sum_of_odd_numbers()
    #odd_number_average()

    


        

