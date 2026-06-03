#This program generates printable additional tests
import random
def geratete_additional_questions():
    for i in range(1, 6):
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
        print(f"{i}. What is {num1} + {num2}?")
geratete_additional_questions()

def test_generator():
    for _ in range(1, 6):
        print(f"Question {_}: {random.randrange(1,10)} + {random.randrange(1,10)} = ____")

test_generator()