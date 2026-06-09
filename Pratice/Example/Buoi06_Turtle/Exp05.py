import turtle as t
window = t.Screen()

#variable
x=0
y=0
#Move pen
t.penup()
t.goto(x,y)
t.pendown()
#pen color,size and speeds
t.pencolor("Green")
t.pensize("1")
t.speed(0)
#Draw
t.bgcolor("black")
color = ["red","green","blue","yellow"]
for x in range(200):
    t.pencolor(color[x%4])
    t.forward(x)
    t.left(91)


t.mainloop()