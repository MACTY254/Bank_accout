#This program reads students name in a file and stores them in a list
import random
def read_students(filename):
    with open(filename, 'r') as file:
        students = [line.strip() for line in file.readlines()]
    return students
def select_students(students):
    return random.sample(students, 20)
def pick_8_students(selected):
    return selected[:4] + selected[-4:]
def find_perfects(students):
    alphabets = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T","U", "V", "W", "X", "Y", "Z"]
    seed = random.choice(alphabets)
    print(seed)
    perfects = [name for name in students if name.startswith(seed)]
    return  perfects
def main():
    students = read_students("name.txt")
    selected20 = select_students(students)
    students8 = pick_8_students(selected20)
    perfects = find_perfects(students8)
    print(f"20 random students are {selected20} and the 8 choosen ones are {students8}")
    if len(perfects) != 0:
        print(f"Perfects are selected {perfects}")
    else:
        print("No perfect found")
if __name__ == "__main__":
    main()

