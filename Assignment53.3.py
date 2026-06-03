# This program asks the the user to enter a single_digit number with nothing seperating them
def single_digit_number():
    #Get the string from the user
    number = input("Enter a single of digit numbers: ")
    total = 0
    try:
        for num in number:
            total += int(num)
        # Display the results
        print(f"The sum of the digits is: {total}")
        return total
    except Exception as error:
        print(f"Program ended in an error: {error}")
def check_multiple_of_5(total):
    if total % 5 == 0:
        print(f"{total} is a multiple of 5")
    else:
        print(f"{total} is not a multiple of 5")

# Call the main function 
if __name__ == "__main__":
    total = single_digit_number() 
    if total % 2 == 0:
        print(f"The sum of the numbers {total} is even")
    else:
        print(f"The sum of the numbers {total} is odd")
    check_multiple_of_5(total)
    