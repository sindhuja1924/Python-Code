import turtle
t=turtle.Turtle()
t.begin_fill()
#t.backcolor("cyan")
t.color("red","green")
for i in range(4):
    t.forward(200)
    t.left(90)
t.end_fill()

k=["blue","white","red","yellow","pink"]
c=0

for i in range(100,0,-20):
    t.color(k[c])   
    t.begin_fill()
    t.circle(i)
    c+=1
    t.end_fill()



turtle.done()

