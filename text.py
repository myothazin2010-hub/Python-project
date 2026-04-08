import turtle

wn = turtle.Screen()
wn.bgcolor("pink")

pen = turtle.Turtle()
pen.color('#EE0943')
pen.hideturtle()
pen.speed(0)

style = ('Arial',40,'bold')
pen.write('HELLO PYTHON TURTLE', font=style, align='center')

wn.mainloop()