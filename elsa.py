import turtle

elsa = turtle.Turtle()
elsa.color('white')
turtle.Screen().bgcolor("dark green")

for i in range(10):
    for i in range(2):
        elsa.forward(100)
        elsa.right(60)
        elsa.forward(100)
        elsa.right(120)
    elsa.right(36)

turtle.done


