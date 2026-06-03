#input from the user
score= int(input("Enter the score: "))
#Test the condition
if score>= 40 and score <= 49:
   # print("again",True)
   again = True
else:
   # print("again",False)
   again = False
print(f"The value of score is {score} and the value of again is {again}")
