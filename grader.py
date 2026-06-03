#This program creates test score of a student
#Define costants to store score cut-offs
A_GRADE=90
B_GRADE=80
C_GRADE=70
D_GRADE=60

student_score=int(input("enter the student score: "))
if student_score >= A_GRADE:
    print("The student scored an A")
elif student_score >= B_GRADE:
    print("The student scored a B")
elif student_score >= C_GRADE:
    print("The student scored a C")
elif student_score >= D_GRADE:
    print("The student scored a D")
else:
    print("The student scored an F")
