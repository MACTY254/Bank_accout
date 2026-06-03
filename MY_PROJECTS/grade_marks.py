# This program calculates helps the teacher to record students marks and find their grade
# Group Task: Student Grade Program 
# (Using Functions)
# Task:
# Write a Python program that helps a teacher
# record students’ marks and find their grades.
# 1.Your program should be able to:
# Add a student’s name and three subject marks.
# 2.Calculate the average marks.
# 3.Decide the grade based on the average:
# 70 and above → A
# 60–69 → B
# 50–59 → C
# 40–49 → D
# Below 40 → F
# 1.Display all students’ names, averages, and grades.
# Requirements:
# .Use functions for each task (e.g. add student, 
# find average, find grade, show results).
# .Use a loop so that users can enter more than
# one student.
# .Display results in a clear way.
students = []
average = []
grade = []
count = int(input("Enter number of students: "))
for i in range(count):
# while True:
    if i==3:
        break
    # if i==2:
    #     continue

def add_student():
    name = input("Enter Student name ")
    return name
add_student()   
# def  marks():
m1 = float(input("Enter Mathematics marks "))
m2 = float(input("Enter Science marks "))
m3 = float(input("Enter Creative arts marks "))
average = (m1+m2+m3) / 3
print(f"The average is: {average:.2f}")
#     return average
# marks() 
def assign_grade():
    if average >= 70 and average <= 100:
        return 'A'
    elif average >= 60 and average < 70:
        return 'B'
    elif average >= 50 and average < 60:
        return 'C'
    elif average >= 40 and average < 50:
        return 'D'
    else:
        return 'E'
# grade = assign_grade()  
# print(grade)
def display_table():
    print("\n---STUDENT RESULTS---")
    print("Name ")









# count = int(input("Enter number of students: "))
# for i in range(count):
# # while True:
#     if i==3:
#         break
#     # if i==2:
#     #     continue
#     def add_student():
#         name = input("Enter student name: ")
#         return name
#     add_student()
# # def marks():
#     m1 = float(input("Enter marks for subject 1: "))
#     m2 = float(input("Enter marks for subject 2: "))
#     m3 = float(input("Enter marks for subject 3: "))
#     average = (m1 + m2 + m3) / 3
#     print(f"The average marks are: {average}")    
#     def assign_grade():
#         if average >= 70:
#             grade = 'A'
#         elif average >= 70:
#             grade = 'B'
#         elif average >= 60:
#             grade = 'C'
#         elif average >= 50:
#             grade = 'D'
#         else:
#             grade = 'F'
# # grade = assign_grade()
#     # return grade
#         print(grade)
#     assign_grade()   
# print(f"The grade is: {assign_grade()}")