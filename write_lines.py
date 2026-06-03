# This program uses the writelines method to save a list of strings to a file.
def main():
    # Create a list of strings.
    cities = ['New York', 'Boston', 'Atlanta', 'Dallas']
    # Open a file for writing.
    outfile = open('cities.txt', 'w')
    # Write the list to the file.
    for city in cities: 
        outfile.writelines(city + "\n")
    # Close the file.
    outfile.close()
if __name__ == "__main__":
    main()