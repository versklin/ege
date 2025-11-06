from turtle import *
a=25
tracer(0)
for i in range(2):
    forward(a*14)
    left(270)
    backward(a*12)
    right(90)
penup()
forward(a*9)
right(90)
backward(a*7)
left(90)
pendown()
for i in range(2):
    forward(a*13)
    right(90)
    forward(a*6)
    right(90)
penup()
for i in range(-50, 50):
    for j in range(-50,50):
        goto(a*i,a*j)
        dot(3,'red')
done()