import turtle
import time
import random

def moveleft():
    xb=ball.xcor()
    ball.setx(xb-random.randint(10,20))

def moveright():
    xb=ball.xcor()
    ball.setx(xb+random.randint(10,20))

def movedown():
    yb=ball.ycor()
    ball.sety(yb-random.randint(10,20))

def moveup():
    yb=ball.ycor()
    ball.sety(yb+random.randint(10,20))

wn=turtle.Screen()
wn.title("Bouncing Ball")
wn.bgcolor("cyan")

wn.setup(width=600, height=600)

ball=turtle.Turtle()

ball.color("red")
ball.speed()
ball.shape("circle")
ball.shapesize(stretch_wid=6, stretch_len=6)
ball.penup()


h=0


while True:
    h= random.randint(0,4)
    if h == 0:
        moveleft()
    if h==1:
        ball.setx(0)
        ball.sety(0)
    if h==2:
       moveright()
    if h==3:
       moveup()
    if h==4:
       movedown()
        
    
    if ball.xcor()>=300 or ball.ycor()>=300:
        h=1

    wn.update()
    
    




