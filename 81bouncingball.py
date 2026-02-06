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



wn.listen()
wn.onkeypress(moveleft,"l")
wn.onkeypress(moveright,"r")
wn.onkeypress(movedown,"d")
wn.onkeypress(moveup,"u")

while True:
    wn.update()

   
    
    




