
def tail_numbers(random_numbers):
    tail = random_numbers[-10:]
    sorted_tail = sorted(tail)
    print(f"The original list is {random_numbers}")
    print(f"The sorted list: {sorted_tail}")
if __name__ == "__main__":
    tail_numbers()