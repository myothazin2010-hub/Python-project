import random
import turtle as t

def get_line_length():
    choice = input("Enter line length (long, medium , short): ").lower()
    if choice == 'long':
        return 250
    elif choice == 'medium':
        return 200
    else:
        return 100
    
def get_line_width():
    choice = input("Enter line width (superthick, thick ,thin): ").lower()
    if choice == 'superthick':
        return 40
    elif choice == 'thick':
        return 25
    else:
        return 10
    
def inside_window():
    left = (-t.window_width() / 2)+100
    right = (t.window_width() / 2)-100
    top = (t.window_height() / 2)-100
    bottom = (-t.window_height() / 2) + 100
    x, y = t.pos()
    return left < x < right and bottom < y < top

def move_turtle(line_length):
    colors = ['red','orange','yellow','green','blue','purple']
    t.pencolor(random.choice(colors))

    if inside_window():
        t.right(random.randint(0,180))
        t.forward(line_length)
    else:
        t.backward(line_length)

# main
line_length = get_line_length()
line_width = get_line_width()

screen = t.Screen()
screen.bgcolor('black')

t.shape('turtle')
t.fillcolor('green')
t.speed('fastest')
t.pensize(line_width)

for i in range(200):
    move_turtle(line_length)

t.done()