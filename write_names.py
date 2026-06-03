#This program gets three names from the user and writes them to a file
def main():
    #Get the 3 names
    print("Enter the names of three friends")
    name1 = input("Friend #1: ")
    name2 = input("Friend #2: ")
    name3 = input("Friend #3: ")
    #Open a file named myfile.txt
    myfile = open("myfriend.txt",'w')
    #write names to a file
    myfile.write(f"{name1}" + "\n")
    myfile.write(f"{name2}" + "\n")
    myfile.write(f"{name3}" + "\n")
    #close the file
    myfile.close()
    print("The names were written to friends.txt")
    #Call the main function
if __name__ =="__main__":
    main()