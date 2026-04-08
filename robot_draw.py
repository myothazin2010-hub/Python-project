import turtle as t

def rectangle(horizontal, vertical, color):
    t.pendown()
    t.pensize(1)
    t.color(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(horizontal)
        t.right(90)
        t.forward(vertical)
        t.right(90)
    t.end_fill()

# setup
t.penup()
t.speed("slow")
t.bgcolor("yellow")

# feet
t.goto(-100, -200)      # right foot
rectangle(50, 20, "blue")


t.penup()
t.goto(-170, -200)      # left foot
rectangle(50, 20, "blue")

# legs
t.penup()
t.goto(-25, -100)
rectangle(15, 100, "grey")

t.penup()
t.goto(-55, -100)
rectangle(-15, 100, "grey")

# body
t.penup()
t.goto(-90, 100)
rectangle(100, 150, "red")

# arms
t.penup()
t.goto(-150, 70)
rectangle(60, 15, "grey")

t.penup()
t.goto(-150, 110)
rectangle(15, 40, "grey")

t.penup()
t.goto(10, 70)
rectangle(60, 15, "grey")

t.penup()
t.goto(55, 110)
rectangle(15, 40, "grey")

# neck
t.penup()
t.goto(-50, 120)
rectangle(15, 20, "grey")

# head
t.penup()
t.goto(-85, 170)
rectangle(80, 50, "red")

# eyes
t.penup()
t.goto(-60, 160)
rectangle(30, 10, "white")

t.penup()
t.goto(-55, 155)
rectangle(5, 5, "black")

t.penup()
t.goto(-40, 155)
rectangle(5, 5, "black")

# mouth
t.penup()
t.goto(-65, 135)
rectangle(40, 5, "black")

t.hideturtle()
t.done()