#This program checks whether a student qualifies for HELB loan
#The student must score C+ and in first year
#Declare constants to store the grades
A_PLAIN=80
A_MINUS=75
B_PLUS=70
B_PLAIN=65
B_MINUS=60
C_PLUS=55
C_PLAIN=50
C_MINUS=45
D_PLUS=40
D_PLAIN=35
D_MINUS=30

student_score=int(input("Enter student score: "))
year_of_study=int(input("Enter the year of study: "))

if year_of_study==1:
    if student_score >= A_PLAIN:
        print("You qualify for HELB loan")
    elif student_score >= A_MINUS:
        print("You qualify for HELB loan")
    elif student_score >= B_PLUS:
        print("You qualify for HELB loan")
    elif student_score >= B_PLAIN:
        print("You qialify for HELB loan")
    elif student_score >= B_MINUS:
        print("You qalify for HELB loan")
    elif student_score >= C_PLUS:
        print("You qalify for HELB loan")
    elif student_score >= C_PLAIN:
        print("You don't qualify for HELB loan")
    elif student_score >= C_MINUS:
        print("You don't qualify for HELB loan")
    elif student_score >= D_PLUS:
        print("You don't qualify for HELB loan")
    elif student_score >= D_PLAIN:
        print("You don't qualify for HELB loan")
    elif student_score >= D_MINUS:
        print("You don't qualify for HELB loan")
    else:
        print("You don't qualify for a loan")
else:
    print("You must be in first year to qualify for HELB")
    


        

