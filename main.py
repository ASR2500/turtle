import turtle
import random
from itertools import cycle

rules = cycle([(1, 5, 255), (0, 5, 0), (2, 5, 255), (1, 5, 0), (0, 5, 255), (2, 5, 0)])
# 255, 0, 0
# pick out tuple[0] so g, if curr < target then increment by 5
# if we hit the target, then next() on cycle
# curr 
turtle.colormode(255)
turtle.bgcolor(0, 0, 0)
turtle.speed("fastest")
turtle.pensize(5)
turtle.circle(150)

def create_circle(angle, rules, colour):
    rule = next(rules)
    while colour[rule[0]] != rule[2]:
        if colour[rule[0]] < rule[2]:
            colour[rule[0]] += rule[1]
            turtle.pencolor(colour)
            turtle.right(angle)
            turtle.circle(150)

        elif colour[rule[0]] > rule[2]:
            colour[rule[0]] -= rule[1]
            turtle.pencolor(colour)
            turtle.right(angle)
            turtle.circle(150)
            
    create_circle(5, rules, colour)

create_circle(5, rules, [255, 0, 0])
