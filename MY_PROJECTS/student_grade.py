# Group Task: Student Grade Program 

students = []          # to store names
averages = []          # to store average marks
grades = []            # to store grades


def add_student():
    name = input("Enter Student name: ")
    return name


def get_marks():
    m1 = float(input("Enter Mathematics marks: "))
    m2 = float(input("Enter Science marks: "))
    m3 = float(input("Enter Creative Arts marks: "))
    average = (m1 + m2 + m3) / 3
    return average


def assign_grade(average):
    if average >= 70 and average <= 100:
        return 'A'
    elif average >= 60:
        return 'B'
    elif average >= 50:
        return 'C'
    elif average >= 40:
        return 'D'
    else:
        return 'F'


def show_results():
    print(" STUDENT RESULTS ")
    print(f"{'Name':<20}{'Average':<10}{'Grade'}")
   

    for i in range(len(students)):
        print(f"{students[i]:<20}{averages[i]:<10.2f}{grades[i]}")



# Enter more students 
while True:
    name = add_student()
    avg = get_marks()
    grade = assign_grade(avg)

    students.append(name)
    averages.append(avg)
    grades.append(grade)

    more = input("Add another student? (yes/no): ").lower()
    if more != "yes":
        break

show_results()