import turtle
import random 

screen = turtle.Screen()
screen.title("Turtle Graphics")
screen.bgcolor("lightblue")

screen.colormode(255)
screen.bgcolor((255, 255, 255))

pen = turtle.Turtle()
pen.speed(0)
pen.shape("turtle")


def retangulo(x,y,w,h,cor):
    pen.penup()
    pen.fillcolor(cor)
    pen.begin_fill()
    pen.setpos(x,y)
    pen.pendown()
    pen.color(cor)
    pen.forward(w) #largura
    pen.left(90)
    pen.forward(h) #altura
    pen.left(90)
    pen.forward(w)
    pen.left(90)
    pen.forward(h)
    pen.left(90)
    pen.end_fill()

for i in range(100):
    x = random.randint(-300, 300)
    y = random.randint(-200, 200)
    w = random.randint(50, 300)
    h = random.randint(50, 300)
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    retangulo(x, y, w, h, (r, g, b))

turtle.done()
