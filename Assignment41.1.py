#This program allows the user to enter test scores for 10 students and stores them in a list
#Create ann empty list to store the test scores
def get_scores():    
    test_scores = []
    #Collect scores for ten students
    for i in range(1, 11):
        while True:
            try:
                score = float (input(f"Enter the score for student:"))
                if 0 <= score <= 100:
                    test_scores.append(score)
                    break
                else:
                    print("Score must be between 0 and 100 ")
            except ValueError:
                print("Invalid input. Please enter a number")
    return test_scores            
#Use a function to assign grade
def assign_grade(score):
    if score > 80:
        return "GRADE A"
    elif score >= 70 and score < 80:
        return "GRADE B"
    elif score >= 60 and score < 70:
        return "GRADE C"
    elif score >= 50 and score < 60:
        return "GRADE D"
    else:
        return "FAIL"
if __name__ == "__main__":
    #itererate through the score and print the grades
    test_scores = get_scores()
    print("\nStudent Grades: ")
    for score in test_scores:
        grade = assign_grade(score)
        print(f"Student {test_scores.index(score)+ 1}: Score {score},{grade}")
    

     
            


