#This pogram checks whether a student qualifies for HELB
#The student must have scored C+ snd in first year
#Declare constants to store grades
A_GRADE=80
A_MINUS=75
B_PLUS=70
B_PLAIN=65
B_MINUS=60
C_PLUS=55
C_PLAIN=50
C_MINUS=45
D_PLUS=40
D_PLUS=35
D_MINUS=30

student_score=int(input("Enter student score: "))
year_of_study=int(input("Enter year of study: "))

if year_of_study==1:
    if student_score >= C_PLUS:
        print("You qualify for HELB")
    else:
        print("You don't qualify for a loan")
else:
    print("You must be in first year to qualify for HELB")


