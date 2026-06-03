#This module converts time in hours and minutes
def time_converter(minutes):
    hours = minutes // 60
    converted_minutes = minutes % 60 
    return hours, converted_minutes
if __name__ == "__main__":
    minutes = int(input("Enter minutes "))
    time_converter(minutes)