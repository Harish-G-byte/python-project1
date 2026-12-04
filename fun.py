import tkinter as tk
import random

root = tk.Tk()
root.title("FUN ZONE 3.0")
root.geometry("650x750")
root.configure(bg="#100505")
root.resizable(False, False)

RED = "#ff2020"
DARK = "#241010"
WHITE = "#ffffff"

score = 0
secret_number = random.randint(1, 10)
spinning = False

funny_messages = [
    "😂 You are the CEO of fun!",
    "🚀 Your future is loading...",
    "😎 Coolness level: Maximum!",
    "🍕 Pizza is your superpower!",
    "🤖 No boredom detected!",
    "🔥 You are a superstar!"
]

quiz_questions = [
    ("Which language is this app written in?", ["Python", "Java", "C"], 0),
    ("Which company created Python?", ["Google", "Python Software Foundation", "Microsoft"], 1),
    ("Which symbol starts a Python comment?", ["//", "#", "/*"], 1)
]

def show(message):
    result.config(text=message)

def add_score(points):
    global score
    score += points
    score_label.config(text=f"⭐ SCORE: {score}")

def funny():
    show(random.choice(funny_messages))

def mystery():
    prizes = [
        "🏆 You won the GOLD CUP!",
        "🎁 Surprise gift unlocked!",
        "⭐ You are a superstar!",
        "😂 You won the FUNNY AWARD!",
        "💎 Diamond prize unlocked!"
    ]
    show(random.choice(prizes))
    add_score(5)

def reset_score():
    global score
    score = 0
    score_label.config(text="⭐ SCORE: 0")
    show("Welcome back to FUN ZONE 3.0!")

# Animated lucky wheel
wheel_items = [
    "🏆 GOLD",
    "⭐ STAR",
    "🎁 GIFT",
    "😂 FUN",
    "💎 DIAMOND",
    "🍕 PIZZA"
]

def spin_wheel():
    global spinning
    if spinning:
        return
    spinning = True
    animate_wheel(0)

def animate_wheel(step):
    global spinning

    if step < 15:
        show("🎡 " + random.choice(wheel_items))
        root.after(100 + step * 15,
                   lambda: animate_wheel(step + 1))
    else:
        prize = random.choice(wheel_items)
        show("🎡 WINNER: " + prize)
        add_score(10)
        spinning = False

# Number guessing game
def start_guess():
    global secret_number
    secret_number = random.randint(1, 10)

    show("🎯 Guess a number from 1 to 10!\nUse the number buttons below.")

def guess(number):
    global secret_number

    if number == secret_number:
        show("🎉 CORRECT! YOU WON 20 POINTS!")
        add_score(20)
        secret_number = random.randint(1, 10)
    elif number < secret_number:
        show("⬆️ Try a HIGHER number!")
    else:
        show("⬇️ Try a LOWER number!")

# Quiz game
quiz_index = 0

def start_quiz():
    global quiz_index
    quiz_index = 0
    show_quiz_question()

def show_quiz_question():
    question, options, answer = quiz_questions[quiz_index]

    show(
        f"🧠 QUESTION {quiz_index + 1}\n\n"
        + question
        + "\n\n"
        + "\n".join(
            f"{i + 1}. {option}"
            for i, option in enumerate(options)
        )
        + "\n\nClick Answer 1, 2 or 3 below."
    )

def answer_quiz(choice):
    global quiz_index

    if quiz_index >= len(quiz_questions):
        return

    question, options, answer = quiz_questions[quiz_index]

    if choice == answer:
        add_score(10)
        show("✅ CORRECT! +10 POINTS")
    else:
        show(f"❌ Correct answer: {options[answer]}")

    quiz_index += 1

    if quiz_index < len(quiz_questions):
        root.after(1000, show_quiz_question)
    else:
        root.after(1000, lambda: show("🏁 QUIZ COMPLETED!"))

def make_button(parent, text, command, color=RED):
    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 11, "bold"),
        bg=color,
        fg=WHITE,
        activebackground="#ff6666",
        activeforeground=WHITE,
        width=19,
        pady=9,
        relief="flat",
        cursor="hand2"
    )

# Header
tk.Label(
    root,
    text="🔥 FUN ZONE 3.0 🔥",
    font=("Arial", 28, "bold"),
    bg="#100505",
    fg=RED
).pack(pady=15)

tk.Label(
    root,
    text="ULTIMATE GAMING EXPERIENCE",
    font=("Arial", 11, "bold"),
    bg="#100505",
    fg="#ffaaaa"
).pack()

score_label = tk.Label(
    root,
    text="⭐ SCORE: 0",
    font=("Arial", 16, "bold"),
    bg="#100505",
    fg="#ffcc33"
)
score_label.pack(pady=10)

# Main card
card = tk.Frame(
    root,
    bg=DARK,
    highlightbackground=RED,
    highlightthickness=3
)
card.pack(padx=25, pady=10, fill="both", expand=True)

tk.Label(
    card,
    text="🎮 GAME CONTROL CENTER",
    font=("Arial", 17, "bold"),
    bg=DARK,
    fg=WHITE
).pack(pady=12)

result = tk.Label(
    card,
    text="❤️ WELCOME TO FUN ZONE 3.0!",
    font=("Arial", 13, "bold"),
    bg="#401414",
    fg=WHITE,
    width=49,
    height=7,
    wraplength=430
)
result.pack(padx=12, pady=10)

# Game buttons
buttons = tk.Frame(card, bg=DARK)
buttons.pack(pady=8)

make_button(buttons, "😂 FUNNY MESSAGE", funny).grid(row=0, column=0, padx=5, pady=5)
make_button(buttons, "🎡 SPIN WHEEL", spin_wheel).grid(row=0, column=1, padx=5, pady=5)

make_button(buttons, "🎁 MYSTERY BOX", mystery).grid(row=1, column=0, padx=5, pady=5)
make_button(buttons, "🎯 NUMBER GAME", start_guess).grid(row=1, column=1, padx=5, pady=5)

make_button(buttons, "🧠 START QUIZ", start_quiz).grid(row=2, column=0, padx=5, pady=5)
make_button(buttons, "🔄 RESET SCORE", reset_score, "#555555").grid(row=2, column=1, padx=5, pady=5)

# Number guessing controls
tk.Label(
    card,
    text="🎯 NUMBER GAME",
    font=("Arial", 12, "bold"),
    bg=DARK,
    fg="#ffaaaa"
).pack(pady=5)

number_frame = tk.Frame(card, bg=DARK)
number_frame.pack()

for number in range(1, 11):
    tk.Button(
        number_frame,
        text=str(number),
        command=lambda n=number: guess(n),
        bg="#8b0000",
        fg=WHITE,
        font=("Arial", 10, "bold"),
        width=3
    ).grid(row=(number - 1) // 5,
           column=(number - 1) % 5,
           padx=3,
           pady=3)

# Quiz answer controls
tk.Label(
    card,
    text="🧠 QUIZ ANSWERS",
    font=("Arial", 12, "bold"),
    bg=DARK,
    fg="#ffaaaa"
).pack(pady=5)

answer_frame = tk.Frame(card, bg=DARK)
answer_frame.pack()

for i in range(3):
    tk.Button(
        answer_frame,
        text=f"ANSWER {i + 1}",
        command=lambda n=i: answer_quiz(n),
        bg="#990033",
        fg=WHITE,
        font=("Arial", 9, "bold"),
        width=12
    ).grid(row=0, column=i, padx=4, pady=5)

tk.Label(
    root,
    text="MADE WITH PYTHON ❤️ | VERSION 3.0",
    font=("Arial", 10, "bold"),
    bg="#100505",
    fg="#ff7777"
).pack(pady=12)

root.mainloop()
