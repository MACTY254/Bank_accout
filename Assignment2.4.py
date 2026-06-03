#This program determines whether a student wins a prize or not
TEST_SCORE = 90
NUMBER_OF_LECTURES = 8

test_score = int(input("Enter test score: "))
number_of_lectures = int(input("Enter the number of lectures: "))
if number_of_lectures >= NUMBER_OF_LECTURES or test_score >= TEST_SCORE:
    print("You win a prize")
else:
    print("You don't get anything")

