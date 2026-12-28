import turtle
import math 

rules = iter([(1, 5, 255), (0, 5, 0), (2, 5, 255), (1, 5, 0), (0, 5, 255), (2, 5, 0)])

turtle.setworldcoordinates(-1500, -1500, 1500, 1500)
turtle.colormode(255)
turtle.bgcolor(0, 0, 0)
turtle.speed(0)
turtle.pensize(1)
turtle.circle(150)


def create_circle(i, fwd, rules, colour):
    rule = next(rules)
    while colour[rule[0]] != rule[2]:
        
        if colour[rule[0]] < rule[2]:
            colour[rule[0]] += rule[1]
        elif colour[rule[0]] > rule[2]:
            colour[rule[0]] -= rule[1]

        angle = 2 + 5 * math.sin(2 * math.pi * i / 60)

        turtle.pencolor(colour)
        turtle.right(angle)
        turtle.forward(fwd)
        turtle.circle(80)

        i += 1

    create_circle(i, fwd, rules, colour)

create_circle(0, 14, rules, [255, 0, 0])
