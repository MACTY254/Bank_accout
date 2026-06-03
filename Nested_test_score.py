#This program calculate average test scores
num_students = int(input("How many students do you have\t"))
#Get the number of test scoes per student
num_test_scores = int(input("How many test scores per sudent\t"))
#Determine each student average test score
for student in range(num_students):
#Initialise an accumilator for test scores
    total = 0.0
    print(f"Student number{student + 1}")
    print("....................")
#Get the student test scores
    for test_num in range(num_test_scores):
        print(f"Test number{test_num + 1}",  end='')
        score =float(input(": "))
        total += score
    average = total / num_test_scores    
    print(f"The average for student number{student + 1} is: {average:.2f}") 
    print(".....................") 
