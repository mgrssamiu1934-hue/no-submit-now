import turtle
t = turtle.Turtle()

# Draw a rectangle
t.forward(200)
t.left(90)
t.forward(95)
t.left(90)
t.forward(200)
t.left(90)
t.forward(95)

#draw a triangle
t.penup()
t.goto(150, 200)

t.pendown()
t.right(90)
t.forward(100)

t.right(120)
t.forward(100)

t.right(120)
t.forward(100)
turtle.done()