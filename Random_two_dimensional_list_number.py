#This program assigns random number to two dimensional lists
import random
#Constants for rows and columns
ROWS = 3
COLS = 4
def main():
    values = [[0, 0, 0, 0],
              [0, 0, 0, 0],
              [0, 0, 0, 0]]
    #Fill the lists with random numbers
    for r in range(ROWS):
        for c in range(COLS):
            values[r][c] = random.randint(1, 100)
    #Dispay the random numbers
    print(values)
#Call the main function
if __name__ == "__main__":
    main()
