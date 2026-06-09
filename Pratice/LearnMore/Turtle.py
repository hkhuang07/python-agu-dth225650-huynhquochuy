from turtle import Turtle, Screen

me = Turtle()
me.color("green")
me.shape("turtle")

def Forward():
    me.forward(20)
def Backward():
    me.backward(20)
def Turnright():
    degree = me.heading()-10
    me.setheading(degree)
    print(degree)
def Turnleft():
    degree = me.heading()+10
    me.setheading(degree)
    print(degree)


display=Screen()
display.listen()
display.onkey(key = "w", fun = Forward)
display.onkey(key = "s", fun = Backward)
display.onkey(key = "a", fun = Turnright)
display.onkey(key = "d", fun = Turnleft)


display.exitonclick()