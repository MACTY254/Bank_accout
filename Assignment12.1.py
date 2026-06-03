#This program prompts the user to enter their ponts for both tests and main exam and converts the values into integers
#Assign the value to test1_points
#Assign a value to test2_points
#Assign a value main_exam points
#Get the total points and the grade
test1_points=int(input("Enter points for test1_score: "))
test2_points=int(input("Enter points for test2_score: "))
main_exam_points=int(input("Enter points for main_exam: "))
if 0 <= test1_points <= 25 and 0 <= test2_points <= 25 and 0 <= main_exam_points <= 50:
    total_points = test1_points + test2_points + main_exam_points
    if total_points >= 80:
        print("You score grade A")
    elif total_points >= 70:
        print("You score grade B")
    elif total_points >= 60:
        print("You score is grade C")
    elif total_points >= 50:
        print("You score grade D")
    else:
        print("You score grade F")
        print(f"Total points{total_points}")
    
else:
    print("Error:invalid points entered")
    print("Error:please enter valid integer numbers")


    