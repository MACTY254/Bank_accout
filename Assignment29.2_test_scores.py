#This program tests test scores
def determine_grade(score):
    if score >= 90 and score <= 100:
        return 'A'
    elif score >= 80 and score <= 89:
        return 'B'
    elif score >= 70 and score <= 79:
        return 'C'
    elif score >= 60 and score <= 69:
        return 'D'
    elif score >= 0 and score <= 59:
        return 'F'
    else:
        return 'invalid value'
def calculate_average(score1, score2, score3, score4, score5):
    return (score1 + score2 + score3 + score4 + score5)/5
def main():
    #Ask the user to enter the five test scores
    score_1 = int(input("Enter test score 1:\t"))
    score_2 = int(input("Enter test score 2:\t"))
    score_3 = int(input("Enter test score 3:\t"))
    score_4 = int(input("Enter test score 4:\t"))
    score_5 = int(input("Enter test score 5:\t"))
    average = calculate_average(score_1, score_2, score_3, score_4, score_5)
    print("\nTest scores and grades:")
    print(f"Average score is: {average} and the grade is: {determine_grade(average)}")
main()


     

    
    
