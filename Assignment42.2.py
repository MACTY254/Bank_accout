#This program sorts items in the lists, reverses the order and prints the highest value in the list
def process_scores(scores):
    #Create a new sorted list in descending order
    sorted_scores = sorted(scores, reverse=True)
    #Get the the highest value in the list
    highest = sorted_scores[0]
    return sorted_scores, highest
if __name__ == "__main__":
    scores = [56, 44, 70, 89, 34, 99, 76, 57]
    sorted_scores, highest = process_scores(scores)
    #Print the highest value
    print(f"The highest value is: {highest}")
    #print the sorted list
    print("Sorted scores (descending):", sorted_scores)


