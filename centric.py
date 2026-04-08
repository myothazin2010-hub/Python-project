import turtle
def concentricCircles(ttl):
    "Print 10 concentric circles"
    r=10
    for i in range(10) :
        ttl.circle(r*i)
        ttl.up()
        ttl.sety((r*i)*(-1))
        ttl.down()
Ben = turtle.Turtle()
Ben.up(); Ben.goto(0,-150)
Ben.down(); Ben.pencolor('Red')
concentricCircles(Ben)