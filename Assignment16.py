#This program shows ponts awarded in the number of books purchased
#Ask the customer to enter number of books purchased
#if num_of_books < 2,he or she earns 0 points
#elif num_of_books < 4,he or she earns 5 points
#elif num_of_books < 6,he or she earns 15 points
#elif num_of_books < 8, he or she earns 30 points
#else he or she earns 60 points
num_of_books =int(input("Enter number f books purchased: "))
if num_of_books == 0:
    print("You earn 0 points ")
elif num_of_books == 2:
    print("You earn 5 points")
elif num_of_books == 4:
    print("You earn 15 ponts")
elif num_of_books == 6:
    print("You earn 30 points")
elif num_of_books >= 8:
    print("You earn 60 points")

