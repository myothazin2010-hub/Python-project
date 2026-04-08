import turtle
import time

wn = turtle.Screen()
wn.bgcolor("black")

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

colors = ["red","yellow","green","cyan","magenta","violet","gold"]
style = ('Arial',40,'bold')

for i in range(12) :
    pen.clear()
    pen.color(colors[i % len (colors)])
    pen.write('Welcome', font=style, align = 'center')
    time.sleep(0.3)

wn.mainloop()