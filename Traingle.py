import turtle
def drawTriangle(ttl,x,y,length):
    ttl.penup()
    ttl.goto(x,y)
    ttl.setheading(180)
    ttl.pendown()
    for count in range(6):
        ttl.forward (length)
        ttl.right(120)
    ttl.penup
Bob = turtle.Turtle()
Bob.speed(10)
Bob.pensize(3)
drawTriangle(Bob,2,2,150)

turtle.done()