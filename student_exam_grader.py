#This program calculates and grade average score of student tests
def get_students_scores():
    students_lists = []
    num_students = int(input("Enter number of students: "))
    students_tests = [0] * 5
    for i in range(num_students):
        for j in range(len(students_tests)):
            test_score = int(input("Enter score for test: "))
            students_tests[j] = test_score
        students_lists.append(students_tests)
    return students_lists
def get_average_scores(students_lists):
    average_scores = []
    for student in students_lists:
        sum = 0
        for score in student:
            sum += score
        average = sum / len(student)
        average_scores.append(average)
        sum = 0
    print(average_scores)
if __name__ == "__main__":
    students_lists = get_students_scores()
    get_average_scores(students_lists)
