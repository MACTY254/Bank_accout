#This program counts the number of characters that appears in a string
def main():
    my_string = "I love riding a bicycle"
    #initialize the counter to be 0
    space_count = 0
    char_count = 0
    #Loop through each character in the string
    for ch in my_string:
        if ch == " ":
            space_count += 1
        else:
            char_count += 1
    #Display the results
    print(f"The number of spaces are: {space_count} and the number of characters are: {char_count}")
#Call the main function
if __name__ == "__main__":
    main()