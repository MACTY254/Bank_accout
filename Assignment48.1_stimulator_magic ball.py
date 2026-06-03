#This program stimulates a 8 magic ball andstors the responses in a text file
import random
def read_responses(filename):
    #Read the responses from a file into a list
    with open("8_ball_responses.txt", 'r') as file:
        responses = [line.strip() for line in file.readlines()]
        return responses
def magic_8_ball(responses):
    print("Welcome to the magic 8 ball")
    print("Ask yes / no question (or type quit to stop)")
    while True:
        question = input("\nWhat is your question? ")
        #Check if the user wants to quit
        if question.lower() == "quit":
            print("Thanks for playing")
            break
    #Pick a random response
        answer = random.choice(responses)
        print(answer)
#Call the main function
if __name__ ==  "__main__":
    responses = read_responses("8_ball_responses.txt")
    magic_8_ball(responses)

