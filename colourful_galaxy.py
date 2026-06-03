import turtle
t = turtle.Turtle()
#clouding.com
s = turtle.Screen()
colours=['orange', 'red', 'magneta', 'blue', 'yellow', 'green', 'cyan', 'purple']
s.bgcolor('black')
t.pensize('2')
t.speed(5)
for x in range(360):
    t.pencolor(colours[x%6])
    t.width(x//100+1)
    t.forward(x)
    t.right(59)
    turtle.hideturtle()