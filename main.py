import turtle
import math 
from itertools import cycle

# Or use iter() for finite pattern
rules = cycle([(1, 5, 255), (0, 5, 0), (2, 5, 255), (1, 5, 0), (0, 5, 255), (2, 5, 0)])

# Set global rules
turtle.setworldcoordinates(-1500, -1500, 1500, 1500)
turtle.colormode(255)
turtle.bgcolor(0, 0, 0)
turtle.speed(0)
turtle.pensize(1)


def create_circle(i, fwd, rules, colour):
    channel, interval, target = next(rules)
    while colour[channel] != target:
        
        if colour[channel] < target:
            colour[channel] += interval
        elif colour[channel] > target:
            colour[channel] -= interval

        # Oscillate rotation between -3° and 7° every 60 iterations
        angle = 2 + 5 * math.sin(2 * math.pi * i / 60)

        turtle.pencolor(colour)
        turtle.right(angle)
        turtle.forward(fwd)
        turtle.circle(80)

        i += 1

    create_circle(i, fwd, rules, colour)

create_circle(0, 14, rules, [255, 0, 0])
