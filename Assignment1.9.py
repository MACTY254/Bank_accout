#This program shows grading system for student scores
#Define costants to store score cut offs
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

student_score=int(input("Enter the student score: "))
if student_score >= A_PLAIN:
    print("The student scored an A plain: ")
elif student_score >= A_MINUS:
    print("The student  scored an A minus: ")
elif student_score >= B_PLUS:
    print("The student scored a B plus: ")
elif student_score >= B_PLAIN:
    print("The student scored a B plain: ")
elif student_score >= B_MINUS:
    print("The student scored a B minus" )
elif student_score >= C_PLUS:
    print("The student scored a C plus: ")
elif student_score >= C_PLAIN:
    print("The student scored a C plain: ")
elif student_score >= C_MINUS:
    print("The student scored a C minus: ")
elif student_score >= D_PLUS:
    print("The student scored a D plus: ")
elif student_score >= D_PLAIN:
    print("The student scored a D minus: ")
elif student_score >= D_MINUS:
    print("The student scored a D minus")
else:
    print("The student scored an E: ")

