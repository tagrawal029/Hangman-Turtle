#HANGMAN -AWESOME- LOL!

import turtle

tanush = turtle.Turtle()

turtle.setworldcoordinates(-1, -1, 1000, 1000)
tanush.hideturtle()
tanush.speed(7)

tanush.forward(250)#hanger
tanush.penup()
tanush.back(125)
tanush.pendown()
tanush.left(90)
tanush.forward(800)
tanush.right(90)
tanush.forward(250)
tanush.right(90)
tanush.forward(250)
tanush.penup()
tanush.forward(100)
tanush.left(90)
tanush.pendown()

tanush.circle(50)#head
tanush.right(90)
tanush.forward(150)#body
tanush.right(45)
tanush.forward(110)#leg 1

tanush.penup()
tanush.left(135)
tanush.forward(160)
tanush.left(135)
tanush.pendown()
tanush.forward(115)#leg 2


tanush.penup()
tanush.right(135)
tanush.forward(100)
tanush.left(90)

tanush.forward(175)
tanush.penup()
tanush.left(135)
tanush.pendown()
tanush.forward(145)#arm 1
tanush.right(90)
tanush.forward(145)#arm 2

tanush.penup()
tanush.forward(33)
tanush.right(135)
tanush.forward(112)

tanush.pendown()
tanush.penup()
tanush.forward(30)
tanush.pendown()


tanush.penup()
tanush.right(90)
tanush.forward(10)
tanush.right(90)
tanush.forward(15)
tanush.pendown()
tanush.left(90)
tanush.forward(5)#nose
tanush.left(90)
tanush.forward(3)
tanush.left(90)
tanush.forward(5)
tanush.left(90)
tanush.forward(3)
tanush.penup()
tanush.left(90)
tanush.forward(20)
tanush.right(90)
tanush.back(20)

tanush.pendown() #mouth
import math
tanush.right(210)
for i in range(10):
    tanush.forward(math.sqrt(i)*-1)
    tanush.left(i%9)

tanush.left(180)
for i in range(10):
    tanush.forward(math.sqrt(i)*1)
    tanush.left(i%9)

tanush.right(135)
tanush.penup()
tanush.forward(40)
tanush.right(135)


tanush.pendown()

tanush.right(90)#eye 1
tanush.forward(16)
tanush.back(8)
tanush.left(90)
tanush.back(8)
tanush.forward(16)
tanush.left(45)
tanush.penup()
tanush.forward(25)
tanush.pendown()

tanush.left(45)#eye 2
tanush.forward(16)
tanush.back(8)
tanush.left(90)
tanush.back(8)
tanush.forward(16)

tanush.hideturtle()
turtle.done()


