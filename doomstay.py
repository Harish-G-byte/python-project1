
import tkinter as tk
import turtle
import random
import math

# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("AVENGERS: DOOMSDAY")
root.geometry("900x700")
root.configure(bg="#020503")

title = tk.Label(
    root,
    text="MARVEL CINEMATIC INTRO",
    font=("Arial", 20, "bold"),
    fg="#00ff55",
    bg="#020503"
)
title.pack(pady=8)

canvas = tk.Canvas(
    root, width=900, height=570,
    bg="#020503", highlightthickness=0
)
canvas.pack()

screen = turtle.TurtleScreen(canvas)
screen.bgcolor("#020503")
screen.tracer(0)

pen = turtle.RawTurtle(screen)
pen.hideturtle()
pen.speed(0)
pen.penup()

# ---------------- PARTICLES ----------------

particles = []

for i in range(65):
    particles.append([
        random.randint(-440, 440),
        random.randint(-270, 270),
        random.uniform(0.5, 2)
    ])

# ---------------- DRAWING FUNCTIONS ----------------

def polygon(points, fill, outline=None):
    pen.penup()
    pen.goto(points[0])
    pen.color(outline or fill, fill)
    pen.begin_fill()
    pen.pendown()

    for point in points[1:]:
        pen.goto(point)

    pen.goto(points[0])
    pen.end_fill()
    pen.penup()


def ellipse(cx, cy, rx, ry, color):
    pen.penup()

    for i in range(361):
        a = math.radians(i)
        x = cx + rx * math.cos(a)
        y = cy + ry * math.sin(a)

        if i == 0:
            pen.goto(x, y)
            pen.pendown()
        else:
            pen.goto(x, y)

    pen.color(color)
    pen.penup()


def line(points, color, width=2):
    pen.penup()
    pen.color(color)
    pen.pensize(width)
    pen.goto(points[0])
    pen.pendown()

    for point in points[1:]:
        pen.goto(point)

    pen.penup()


def write_text(x, y, text, size, color):
    pen.penup()
    pen.goto(x, y)
    pen.color(color)
    pen.write(
        text,
        align="center",
        font=("Arial", size, "bold")
    )


# ---------------- DOCTOR DOOM ----------------

def draw_doom(y):
    # Green cloak
    polygon([
        (-115, y - 100),
        (-165, y - 190),
        (-190, y - 280),
        (190, y - 280),
        (165, y - 190),
        (115, y - 100),
        (80, y - 40),
        (-80, y - 40)
    ], "#07351d", "#16a34a")

    # Hood
    polygon([
        (-105, y + 110),
        (-140, y + 35),
        (-115, y - 105),
        (0, y - 150),
        (115, y - 105),
        (140, y + 35),
        (105, y + 110),
        (0, y + 155)
    ], "#052d18", "#138b42")

    # Metallic mask
    polygon([
        (-65, y + 75),
        (65, y + 75),
        (80, y + 5),
        (45, y - 85),
        (0, y - 115),
        (-45, y - 85),
        (-80, y + 5)
    ], "#9ba5a2", "#d5e0dc")

    # Mask details
    line([(-65, y + 40), (65, y + 40)], "#47514f", 3)

    # Glowing eyes
    line([
        (-52, y + 20),
        (-20, y + 12)
    ], "#00ff66", 7)

    line([
        (20, y + 12),
        (52, y + 20)
    ], "#00ff66", 7)

    # Nose and mouth
    line([
        (0, y + 5),
        (0, y - 40),
        (-15, y - 48),
        (15, y - 48)
    ], "#38413e", 4)

    for i in range(5):
        yy = y - 62 - i * 7
        line([
            (-25, yy),
            (25, yy)
        ], "#343b39", 2)

    # Metallic highlights
    line([
        (-55, y + 55),
        (-35, y + 68),
        (-10, y + 70)
    ], "#e4eeeb", 3)

    line([
        (55, y + 55),
        (35, y + 68),
        (10, y + 70)
    ], "#e4eeeb", 3)


# ---------------- LIGHTNING ----------------

def lightning():
    x = random.randint(-350, 350)
    y = 270

    points = [(x, y)]

    for i in range(7):
        x += random.randint(-35, 35)
        y -= random.randint(20, 45)
        points.append((x, y))

    line(points, "#00ff55", 4)


# ---------------- ANIMATION ----------------

frame = 0
running = False
after_id = None


def animate():
    global frame, after_id

    if not running:
        return

    pen.clear()

    # Moving green particles
    for particle in particles:
        x, y, speed = particle

        pen.goto(x, y)
        pen.dot(random.randint(2, 5), "#00aa44")

        particle[1] -= speed

        if particle[1] < -280:
            particle[1] = 280
            particle[0] = random.randint(-440, 440)

    # Lightning effect
    if frame % 35 < 3:
        lightning()

    # Doom entrance
    entrance = min(frame / 100, 1)
    doom_y = -250 + entrance * 300

    if frame > 15:
        draw_doom(doom_y)

    # Dramatic title reveal
    if frame > 110:
        write_text(
            0, -235,
            "AVENGERS",
            30,
            "#d8e5dc"
        )

    if frame > 145:
        write_text(
            0, -270,
            "D O O M S D A Y",
            27,
            "#00ff55"
        )

    screen.update()

    frame += 1
    after_id = root.after(35, animate)


# ---------------- BUTTONS ----------------

def start():
    global running

    if not running:
        running = True
        animate()


def stop():
    global running, after_id

    running = False

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None


def restart():
    global frame, running, after_id

    stop()
    frame = 0
    start()


controls = tk.Frame(root, bg="#020503")
controls.pack(pady=12)

tk.Button(
    controls,
    text="▶ START",
    command=start,
    bg="#00aa44",
    fg="white",
    font=("Arial", 12, "bold"),
    width=12
).pack(side="left", padx=8)

tk.Button(
    controls,
    text="■ STOP",
    command=stop,
    bg="#aa2222",
    fg="white",
    font=("Arial", 12, "bold"),
    width=12
).pack(side="left", padx=8)

tk.Button(
    controls,
    text="↻ RESTART",
    command=restart,
    bg="#174b32",
    fg="white",
    font=("Arial", 12, "bold"),
    width=12
).pack(side="left", padx=8)

tk.Button(
    controls,
    text="EXIT",
    command=root.destroy,
    bg="black",
    fg="white",
    font=("Arial", 12, "bold"),
    width=12
).pack(side="left", padx=8)

root.mainloop()
