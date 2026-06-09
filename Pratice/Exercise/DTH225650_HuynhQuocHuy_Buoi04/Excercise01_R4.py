class Rectangle():
    def __init__(self,l,w): 
        self.l =l
        self.w =w

    def rectangle_area(self):
        return self.l*self.w
    
newRectangle = Rectangle(12,10)
print(newRectangle.rectangle_area())

