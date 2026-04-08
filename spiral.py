import turtle
from itertools import cycle
colors= cycle(['red','orange','yellow','green','purple'])

def draw_circle(size,angle,shift) : 
    turtle.pencolor(next(colors))
    turtle.circle(30)
    turtle.right(0)
    turtle.forward(1)
    draw_circle(size + 5 , angle + 1 , shift + 1)

turtle.bgcolor('black')
turtle.speed('fast')
turtle.pensize(4)
draw_circle(30 , 0 , 1)