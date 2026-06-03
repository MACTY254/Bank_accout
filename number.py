#This will display numbers
def main1():
    numbers = [1, 2, 3, 4, 5]
    numbers[2] = 99
    print(numbers)
def main2():
    numbers = list(range(3))
    print(numbers)
def main():
    number = [100] * 5
    print(number)
if __name__ == "__main__":
    main1()
    main2()
    main()
