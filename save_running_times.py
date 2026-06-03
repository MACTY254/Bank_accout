#This program saves a sequence of running timesto the video file
from Time_function_converter import time_converter
def main():
    #Get the number of videos in the project
    num_videos = int(input("How many videos are in the project?: "))
    #Open a file to hold the running times
    video_file = open("video_times.txt",'w')
    #Get each video running and write it to the file
    print("Enter the running for each video.")
    for count in range(1, num_videos +1):
        run_time = int(input(f"video time in minutes # {count}:"))
        hours, minutes = time_converter(run_time)

        video_file.write(f"{hours}:{minutes}\n")
    video_file.close()
    print("The times have been saved to the video_times.txt")
    
if __name__ =="__main__":
    main()