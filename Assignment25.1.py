#This program accepts a number times ten as an argument
def times_ten(number):
    return number * 10
def main():
    user_input = int(input("Enter a number: "))
    #Call the function 
    result = times_ten(user_input)
    print(f"The result is: {result}")

main()