import turtle

t = turtle.Turtle()

# Green rectangle
t.Screen()
t.screensize(800,600)
t.color("green")

t.begin_fill()
t.forward(200)
t.left(90)
t.forward(120)
t.left(90)
t.forward(200)
t.left(90)
t.forward(120)

t.end_fill()
t.done()




t.penup()
t.forward(100)
t.pendown()

