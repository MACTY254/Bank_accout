#This program shows if a student has a distinction,credit,pass or failed a text
#Assign value from the user of test1_score
#Assign value from the user of test2_score
#Assign value from the user of main_exam score
#Get to know if the student has a distinction , credit ,pass,or failed the test
test1_score=int(input("Enter test 1 score: "))
test2_score=int(input("Enter test 2 score: " ))
main_exam_score=int(input("Enter main exam score: "))
total_score = test1_score + test2_score+ main_exam_score
if total_score < 50 or main_exam_score < 25:
    print("Fail")
else:
    if total_score >= 80:
        print("You get a distinction")
    elif  total_score >= 60:
        print("You get a credit")
    else:
        print("You get a pass")
