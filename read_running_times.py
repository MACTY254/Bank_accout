#This program the values in the video_time.txt and calculates their total
def main():
    #Open the file in read mode
    video_file = open("video_times.txt",'r')
    #Initialize the totals to be 0
    total = 0
    #Initialize the variable to keep count of videos
    count = 0
    print("Here are the running times for each video:  ")
    #Get the values in the file and total them
    for line in video_file:
        #Convert a line to a float
        run_time = float(line)
        #Add 1 to the count variable
        count += 1
        #display the time
        print("video #",count, ":" run_time, sep = '')
        #Add time to total
        total += run_time
    #Close the file
    video_file.close()
    #display the running totals
    print(f"The running time is {total} seconds")
#Call the main function
if __name__ == "__main__":
    main()

