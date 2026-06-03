#This program draws a pattern using repeated circle
import turtle
import time
def draw_circles():
    NUM_CIRCLES =36
    RADIUS = 90
    ANGLE = 10
    ANIMATION_SPEED = 0
    turtle.speed(ANIMATION_SPEED)

    for _ in range(NUM_CIRCLES):
        turtle.circle(RADIUS)
        turtle.left(ANGLE)
    time.sleep(10)

if __name__ == '__main__':
    draw_circles()
    
