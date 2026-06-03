#This program asks the user  to play a game of rock, papers and scissors against the computer
import random
def play_game():
    comp_number = random.randint(1, 3)
    if comp_number == 1:
        comp_choice = "rock"
    elif comp_number == 2:
        comp_choice = "paper"
    else:
        comp_choice = "scissors"
        users_choice = input("Ask the user to enter his or her choice (rock, paper, scissors)")
    #Show comp choice
    print(f"The computer chose { comp_choice}")
    print(f"The user chose {users_choice}")
    #To determine the winner
    if users_choice == comp_choice:
        print("It's a tie! let's play again")
        play_game()
    elif users_choice == "rock" and comp_choice == "scissors":
        print("Rock smashes scissors")
    elif users_choice == "scissors" and comp_choice == "paper":
        print("Siccors cut paper")
    elif users_choice == "rock" and comp_choice == "paper":
        print("Paper wraps rock")
    else:
        print("Invalid choice please choose between rock, paper, or scissors")

play_game()