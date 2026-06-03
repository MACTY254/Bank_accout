import random

def sum_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
if __name__ == "__main__":
    my_list = [1, 2, 3, 4, 5, 6, 7, 8]
    result = sum_list(my_list)
    print(result)
    new_list = random.choices(my_list, k=5)
    print(new_list)
    print(f"Sorted random list is: {sorted(new_list)}")
    