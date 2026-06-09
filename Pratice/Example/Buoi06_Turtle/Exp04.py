import turtle as t
window = t.Screen()

#variable
length = 100
width = 50
#pen color and size
t.pencolor("Green")
t.pensize("1")
t.speed(0)
#Draw
for j in range(1,100,2):
    t.forward(j)
    t.right(90)

#Move pen
x=120
y=0
t.penup()
t.goto(x,y)
t.pendown()

for j in range(1,100,2):
    t.forward(j)
    t.right(120)

#Move pen
x=-200
y=0
t.penup()
t.goto(x,y)
t.pendown()
t.left(60)
for j in range (1,100,2):
    t.forward(j)
    t.right(90)
    t.forward(j/2)
    t.right(90)
    t.forward(j)
    t.right(90)
    t.forward(j/2)
    t.right(90)

#Move pen
x=300
y=0
t.penup()
t.goto(x,y)
t.pendown()
for alpha in range (0,360,15):
    t.seth(alpha)
    t.circle(50)


t.mainloop()