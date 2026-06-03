#This program calculates the area of two rectangles and compares them
#Assign value from user of lengnth variable of rectangle one
#Assign value from user of width variable of rectangle one
#Get area of rectangle one
#Assign value of length variable of rectangle two
#Assign value from user of width variable of rectangle two
#Get area of rectangle two
#Compare the two areas and check which is bigger
length_rec_a =int(input("Enter length of rectangle one: "))
width_rec_a =int(input("Enter width of rectangle one: "))
area_rec_a = length_rec_a * width_rec_a
length_rec_b =int(input("Enter length of rectangle two: "))
width_rec_b =int(input("Enter width of rectangle two: "))
area_rec_b = length_rec_b * width_rec_b
if  area_rec_a > area_rec_b:
    print("rec_a > rec_b")
elif area_rec_a < area_rec_b:
    print("rec_a < rec _b")
else:
    print("rec_a == rec_b")
