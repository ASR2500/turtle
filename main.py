import turtle
import random

turtle.colormode(255)
turtle.bgcolor(0, 0, 0)
turtle.speed("fast")

def create_circle(r, g, b, rad):
    turtle.pensize(10)
    turtle.pencolor(r, g, b)
    turtle.circle(rad)
    create_circle(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255), rad + 10)

create_circle(0, 255, 100, 65)
