#This program build a list of numbers from a selected list and displays their total and average
def list_processor(numbers):
    valid_numbers =[]
    for number in numbers:
        if number >= 0 and number <= 100:
            valid_numbers.append(number)
    total = 0
    for number in valid_numbers:
        total += number
    average = total / len(valid_numbers)
    return total, average, valid_numbers
if __name__ == "__main__":
    numbers = [74, 19, 105, 20, -2, 67, 77, 124, -45, 38]
    total, average, valid_numbers = list_processor(numbers)
    print(f"Old list is: {numbers}")
    print(f"The new list is: {valid_numbers}")
    print(f"Te total of new list is: {total} and average is: {average:.2f}")
    


