#This program read each  players name and golf score as keybord input and writes them in a file golf.txt
def write_score():
    try:

        name = input("Enter players name: ")
        score = input("Enter players score: ")
        file = open("golf.txt", "w")
        file.writelines(f"Name :{name}\n")
        file.writelines(f"Score :{score}\n")
        file.writelines(" ")
        file.close()
    except Exception as error:
        print(error)
def read_score():
    try:
        file = open("golf.txt", 'r')
        name = file.readline().strip()
        while name != "":
            print(name)
            name = file.readline().strip()
        file.close()
    except Exception as error:
        print(error)
if __name__ =="__main__":
    write_score()
    read_score()




