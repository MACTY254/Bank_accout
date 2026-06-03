# This program uses dictionaries to calculate students scores
def students():
    students_scores = {}
    student = 5
    for name in range(student):
        student_name = input("Enter student name: ")
        scores = []
        for score in range(5):
            score = int(input("Enter students scores: "))
            scores.append(score)
        students_scores[student_name] = scores
    return students_scores
if __name__ == "__main__":
    students()