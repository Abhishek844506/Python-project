import turtle
import random
import time


delay=0.1
sc=0
hs=0

bodies=[]

#creating a screen
s=turtle.Screen()
s.title("Snake Game")
s.bgcolor("light blue")
s.setup(width=500,height=500)


#creating a head
h=turtle.Turtle()
h.speed(0)
h.shape("square")
h.color("red")
h.fillcolor("yellow")
h.penup()
h.goto(0,0)
h.direction="stop"


#creating a food for snake
f=turtle.Turtle()
f.speed(0)
f.shape("circle")
f.color("blue")
f.fillcolor("green")
f.penup()
f.ht()
f.goto(100,100)
f.st()


#creating a score board
sb=turtle.Turtle()
sb.penup()
sb.ht()
sb.goto(-220,220)
sb.write("Score:0   | Highest Score:0")


#creating function for moving in all direction
def moveUp():
    if h.direction!="down":
        h.direction="up"
def moveDown():
    if h.direction!="up":
        h.direction="down"
def moveLeft():
    if h.direction!="right":
        h.direction="left"
def moveRight():
    if h.direction!="left":
        h.direction="right"
def moveStop():
    h.direction=="stop"



def move():
    if h.direction=="up":
        y=h.ycor()
        h.sety(y+20)
    if h.direction=="left":
        x=h.xcor()
        h.setx(x-20)
    if h.direction=="down":
        y=h.ycor()
        h.sety(y-20)
    if h.direction=="right":
        x=h.xcor()
        h.setx(x+20)

#event  handling
s.listen()
s.onkey(moveUp, "Up")
s.onkey(moveDown, "Down")
s.onkey(moveLeft, "Left")
s.onkey(moveRight, "Right")
s.onkey(moveStop, "space")


#main loop
while True:
    s.update() #to update the screen
    #check collision with border
    if h.xcor()>240:
        h.setx(-240)

    if h.xcor()<-240:
        h.setx(240)

    if h.ycor()>240:
        h.sety(-240)

    if h.ycor()<-240:
        h.sety(240)

    #check collision with food
    if h.distance(f)<20:
        x=random.randint(-240,240)
        y=random.randint(-240,240)
        f.goto(x,y)
        #incerese the body of snake
        body=turtle.Turtle()
        body.speed(0)
        body.penup()
        body.shape("circle")
        body.color("red")
        bodies.append(body) #append new body in list

        sc=sc+10 #increse the scrore
        delay=delay-0.001 #incree the speed

        if sc>hs:
            hs=sc #update highest scrore
        sb.clear()
        sb.write("Scrore:{}   | Higheest Score:{}".format(sc,hs))

    #move snake bodies
    for i in range(len(bodies)-1,0,-1):
        x=bodies[i-1].xcor()
        y=bodies[i-1].ycor()
        bodies[i].goto(x,y)
    if len(bodies)>0:
        x=h.xcor()
        y=h.ycor()
        bodies[0].goto(x,y)
    move()

#check collision with snake body
    for body in bodies:
        if body.distance(h)<20:
            time.sleep(1)
            h.goto(0,0)
            h.direction="stop"
            #hide bodies
            for body in bodies:
                body.ht()
            bodies.clear()
            sc=0
            delay=0.1
            sc.clear()
            sb.write("Score:{}    | Highest Score:{}".format(sc,hs))
    time.sleep(delay)





# Keep the window open
s.mainloop()