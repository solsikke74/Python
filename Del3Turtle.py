import turtle

skilpadde = turtle.Turtle()

def firkant(lengde):
    for i in range(4):
        skilpadde.forward(lengde)
        skilpadde.left(90)

firkant(50)
firkant(100)
firkant(150)

turtle.done()