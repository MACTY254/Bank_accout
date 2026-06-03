#This program writes three types of data to a file
def main():
    #Open a file named philosophers .txts
    outfile = open("philosophers.txt", 'a')
    #Write name of philosophers to the file
    outfile.write ("John Mark\n")
    outfile.write ("David Lincon\n")
    outfile.write ("Edmund Anderson\n")
    #close file
    outfile.close()
def main():
    infile = open("philosophers.txt",'r')
    #read lines from a file
    line1 = infile.readline()
    line2 = infile.readline()
    line3 = infile.readline()
    infile.close()
    #print the data that was to read into memory
    print(line1)
    print(line2)
    print(line3)
if __name__=="__main__":
    main()