import turtle as t
window = t.Screen()

#variable
x=10
y=-10
length = 100
width = 50
#Move pen
t.penup()
t.goto(x,y)
t.pendown()
#pen color and size
t.pencolor("Green")
t.pensize("5")
#Draw
t.forward(length)
t.right(90)
t.forward(width)
t.right(90)
t.forward(length)
t.right(90)
t.forward(width)
t.right(90)


t.mainloop()