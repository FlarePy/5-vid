import turtle
import colorsys
screen = turtle.Screen()
screen.bgcolor('black')
screen.setup(800, 600)
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
for i in range(500):
    xz = i / 500
    color = colorsys.hsv_to_rgb(xz, 1.0, 1.0)
    t.color(color)
    t.forward(i * 0.1)
    t.left(10)
    if i % 50 == 0:
        t.pensize(i // 100 + 1)
screen.exitonclick()