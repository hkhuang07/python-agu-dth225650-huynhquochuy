import turtle as t
screen = t.getscreen()
t.title("Turtle Graphics: ")

pen=t.getpen()
pen.pensize(1)
t.reset()
t.speed(0)

for alpha in range(0,360,15):
    t.seth(alpha)
    t.circle(100)

t.mainloop()

