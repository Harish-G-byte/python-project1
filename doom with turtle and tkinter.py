
import tkinter as tk
import turtle
import math
import random

# Main Window
root = tk.Tk()
root.title("DOOMSDAY - Space Animation")
root.geometry("900x700")
root.configure(bg="black")

# Title
title = tk.Label(
    root,
    text="D O O M S D A Y",
    font=("Arial", 24, "bold"),
    fg="cyan",
    bg="black"
)
title.pack(pady=10)

# Animation Canvas
canvas = tk.Canvas(
    root, width=900, height=550,
    bg="black", highlightthickness=0
)
canvas.pack()

screen = turtle.TurtleScreen(canvas)
screen.bgcolor("black")
screen.tracer(0)

# Star Field
stars = []

for i in range(120):
    star = turtle.RawTurtle(screen)
    star.penup()
    star.shape("circle")
    star.color(random.choice(
        ["white", "cyan", "light blue"]
    ))
    star.shapesize(0.15)
    star.goto(
        random.randint(-420, 420),
        random.randint(-250, 250)
    )
    stars.append(star)

# Black Hole
hole = turtle.RawTurtle(screen)
hole.penup()
hole.shape("circle")
hole.color("black")
hole.shapesize(5)
hole.goto(0, 0)

# Glowing Black Hole Border
glow = turtle.RawTurtle(screen)
glow.hideturtle()
glow.speed(0)
glow.penup()

# Orbit Rings
rings = []
colors = ["cyan", "blue", "purple", "magenta"]

for i in range(4):
    ring = turtle.RawTurtle(screen)
    ring.hideturtle()
    ring.speed(0)
    ring.penup()
    rings.append(ring)

# Spaceship
ship = turtle.RawTurtle(screen)
ship.penup()
ship.shape("triangle")
ship.color("white")
ship.shapesize(1.5)
ship.setheading(90)

# Animation Variables
angle = 0
ship_angle = 0
running = False
after_id = None

# Draw Orbit Ring
def draw_ring(ring, radius, rotation, color):
    ring.clear()
    ring.color(color)
    ring.pensize(3)

    for i in range(361):
        a = math.radians(i + rotation)

        x = radius * math.cos(a)
        y = radius * 0.35 * math.sin(a)

        if i == 0:
            ring.penup()
            ring.goto(x, y)
            ring.pendown()
        else:
            ring.goto(x, y)

    ring.penup()

# Draw Black Hole Glow
def draw_glow():
    glow.clear()
    for radius, color in [
        (75, "purple"),
        (65, "magenta"),
        (55, "cyan")
    ]:
        glow.penup()
        glow.goto(0, -radius)
        glow.color(color)
        glow.pensize(2)
        glow.pendown()
        glow.circle(radius)
    glow.penup()

# Animation Function
def animate():
    global angle, ship_angle, after_id

    if not running:
        return

    # Moving Stars
    for star in stars:
        x, y = star.position()
        star.goto(x, y - 1)

        if y < -270:
            star.goto(
                random.randint(-420, 420), 270
            )

    # Orbit Rings
    for i, ring in enumerate(rings):
        draw_ring(
            ring,
            100 + i * 25,
            angle * (i + 1),
            colors[i]
        )

    # Black Hole
    draw_glow()
    hole.goto(0, 0)

    # Spaceship Movement
    ship_angle += 2

    x = 230 * math.cos(
        math.radians(ship_angle)
    )
    y = 100 * math.sin(
        math.radians(ship_angle)
    )

    ship.goto(x, y)
    ship.setheading(ship_angle + 90)

    angle += 1

    screen.update()

    after_id = root.after(30, animate)

# Start Button
def start():
    global running

    if not running:
        running = True
        animate()

# Stop Button
def stop():
    global running, after_id

    running = False

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None

# Exit Function
def exit_program():
    global running

    running = False
    root.destroy()

# Controls
controls = tk.Frame(root, bg="black")
controls.pack(pady=12)

tk.Button(
    controls,
    text="START",
    command=start,
    bg="cyan",
    fg="black",
    font=("Arial", 12, "bold"),
    width=12
).pack(side="left", padx=10)

tk.Button(
    controls,
    text="STOP",
    command=stop,
    bg="orange",
    fg="black",
    font=("Arial", 12, "bold"),
    width=12
).pack(side="left", padx=10)

tk.Button(
    controls,
    text="EXIT",
    command=exit_program,
    bg="red",
    fg="white",
    font=("Arial", 12, "bold"),
    width=12
).pack(side="left", padx=10)

# Start Application
root.mainloop()
