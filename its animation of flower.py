
import turtle

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Beautiful Flower Design")

t = turtle.Turtle()
t.speed(0)
t.pensize(2)

# Draw flower petals
colors = ["red", "magenta", "purple", "cyan",
          "blue", "orange", "pink", "yellow"]

for i in range(36):
    t.color(colors[i % len(colors)])
    t.circle(100)
    t.left(10)

# Draw flower centre
t.penup()
t.goto(0, -20)
t.pendown()
t.color("yellow")
t.begin_fill()
t.circle(20)
t.end_fill()

# Draw stem
t.penup()
t.goto(0, -20)
t.setheading(-90)
t.pendown()
t.color("green")
t.pensize(8)
t.forward(180)

# Draw left leaf
t.pensize(2)
t.color("lime")
t.begin_fill()
t.circle(40, 90)
t.left(90)
t.circle(40, 90)
t.end_fill()

# Draw right leaf
t.penup()
t.goto(0, -130)
t.setheading(0)
t.pendown()
t.color("lightgreen")
t.begin_fill()
t.circle(40, 90)
t.right(90)
t.circle(40, 90)
t.end_fill()

# Display message
t.penup()
t.goto(-100, 180)
t.color("white")
t.write("BEAUTIFUL FLOWER",
        font=("Arial", 18, "bold"))

t.hideturtle()

turtle.done()
