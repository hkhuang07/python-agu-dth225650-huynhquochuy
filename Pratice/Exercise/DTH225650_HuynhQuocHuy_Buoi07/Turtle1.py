import turtle as t
#Create turtle screen
s = t.getscreen()
#Create current of turtle
t.home() #Move turtle position to (0,0)
print("Original Create Degree: (",t.xcor(),',',t.ycor(),')')
#Move to in fron of 100 step
t.forward(100)
#Now positiom after move
print("Create current: ",t.pos())
t.setpos(50,50) #Move turtle to create (50,50)
print("Tọa độ hiện tại: ",t.pos())
#Move to behide 100 step
t.backward(100)
#Curent position ò turtle after use backward method 
print("Create curent: ",t.pos())
#To stop the screen to display
t.mainloop() 

