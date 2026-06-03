#This program grades a written exam
def read_student_answers(filename):
    #Read student answer in file and return them as a list
    with open(filename, "r") as file:
        answers = [line.strip().upper() for line in file.readlines()]
        return answers
def grade_exam(correct_answers, student_answers):
    #Grade exams and returns correct answer
    correct_count = 0
    incorrect_questions = []
    for i in range(len(correct_answers)):
        if student_answers [i] == correct_answers [i]:  
            correct_count += 1
        else:
            incorrect_questions.append(student_answers[i])
    incorrect_count = len(incorrect_questions)
    passed = correct_count >= 15
    return correct_count, incorrect_count, incorrect_questions, passed
def answers():
    correct_answers = ['A', 'B', 'A', 'C',
                       'A', 'A', 'C', 'B',
                       'A', 'C', 'A', 'D',
                       'D', 'B','D', 'A',
                       'A', 'D', 'B', 'C' ]
    #Read students answers from the file
    filename = 'student_answers.txt'
    student_answers = read_student_answers(filename)
    correct_count, incorrect_count, incorrect_questions, passed = grade_exam(correct_answers, student_answers)
    #Display results
    print("Exam results")
    print("===========")
    print(f"The correct answers are {correct_count} and incorrect answers are {incorrect_count}")
    print(f"Incorrectly answered questions are {incorrect_questions}")
    if passed:
        print("Result: PASS")
    else:
        print("Result: FAIL")
if __name__ == "__main__":
    answers()

