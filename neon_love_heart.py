import turtle
import random
import math

screen = turtle.Screen()
screen.setup(800, 800)
screen.bgcolor("black")
screen.title("Neon Love Heart")

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

phrases = [
    "I love you",
    "Seni seviyorum",
    "Te amo",
    "Je t'aime",
    "Ich liebe dich",
    "Ti amo",
    "Eu te amo",
    "Я тебя люблю",
    "사랑해",
    "愛してる",
    "我愛你",
    "मैं तुमसे प्यार करता हूँ",
    "Ik hou van jou",
    "Jag älskar dig",
    "Kocham cię",
    "Anh yêu em",
    "Aku cinta kamu",
    "R tebe kocham"
]

def heart(t):
    x = 16 * math.sin(t)**3
    y = (13 * math.cos(t)
         - 5 * math.cos(2*t)
         - 2 * math.cos(3*t)
         - math.cos(4*t))
    return x, y

pen.penup()

for i in range(180):
    t = random.uniform(0, 2 * math.pi)
    x, y = heart(t)

    scale = random.uniform(15, 19)

    pen.goto(x * scale, y * scale)
    pen.color(random.choice(["red", "#ff3030", "#ff5555"]))
    pen.write(
        random.choice(phrases),
        align="center",
        font=("Arial", random.randint(7, 11), "bold")
    )

screen.mainloop()
