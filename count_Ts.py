#This program counts the number of times letter T(uppercase or lowercase) appears in a string
def main():
    #Create a variableto hold count and must start from zero
    count = 0
    #Get the string from the user
    my_string = input ("Enter a sentence: ")
    print(my_string)
    print(list(my_string))
    print(my_string[5])
    #Count the Ts
    for ch in my_string:
        if ch == 'T' or ch == 't':
            count += 1
    #Print the results
    print(f"The letter T appears {count} times")
#Call the main function
if __name__ == "__main__":
    main()