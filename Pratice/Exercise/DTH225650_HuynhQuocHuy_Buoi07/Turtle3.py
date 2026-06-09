import turtle as t
s = t.getscreen()
t.title("Turtle Graphics: ")

pen= t.getpen()
pen.pensize(5)

for i in range(4):
    pen.fd(100)
    pen.rt(90)

t.mainloop()