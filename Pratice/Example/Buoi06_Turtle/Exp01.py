import turtle as t
window = t.Screen()
#Polygon Dwawing
num_sizes = 359
size_len = 80
angle = 360/num_sizes

for _ in range(num_sizes):
    t.forward(100)
    t.right(angle)

t.mainloop()