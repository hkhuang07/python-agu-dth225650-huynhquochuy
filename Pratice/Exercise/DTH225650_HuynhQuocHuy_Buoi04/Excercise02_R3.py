class Rectangle:
    def __init__(self,length,width):
        self.length= length
        self.width = width
    def Perimeter(self):
        return (self.length+self.width)*2
    def Area(self):
        return self.length*self.width
    def display(self):
        print("Length of rectangle: ",self.length,"\nWidth of Rectangle: ",self.width,"\nPerimeter of Rectangle: ",self.Perimeter(),"\nArea of Rectangle: ",self.Area())
    
class Parallelepipede(Rectangle):
    def __init__(self, length, width, height):
        super().__init__(length, width)
        self.height = height
    def Volume(self):
        return self.length*self.width*self.height

myRectangle = Rectangle(7,5)
myRectangle.display()
myParallelepipede = Parallelepipede(7,5,2)
print("The volume of myParallelepiede is: ", myParallelepipede.Volume())
    
