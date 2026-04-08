import turtle
import time
def centeredCircle(ttl , r, x ,y):
    "Draw a cirle with radius r centered at (x,y)"
    ttl.up()
    angle = ttl.heading()
    ttl.setheading(0)
    ttl.goto(0.0)
    ttl.down()
    ttl.circle(75,360,8)
    ttl.up()
    ttl.setheading(angle)
    time.sleep(0.3)
Sam= turtle.Turtle()
centeredCircle(Sam)
    