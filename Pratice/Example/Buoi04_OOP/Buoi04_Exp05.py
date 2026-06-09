class Rectangle:
    def __init__(self,length,width):
        if(length<=0 or width<=0):
            raise Exception("The Size is ")
        self.length = length
        self.width = width
    
    def Perimeter(self):
        return (self.length + self.width)*2
    
    def Square(self):
        return self.length*self.width
    
    def to_string(self):
        return f"Rectangle[ Length = {self.length}, width = {self.width}]"

#Demo 2 Rectangle
rectangle1 = Rectangle(1,2)
rectangle2 = Rectangle(3,4)
print(rectangle1.to_string(), "Square: ", rectangle1.Square())
print(rectangle2.to_string(), "Square: ", rectangle2.Square())

#Input list Rectangle
list_rectangle = list()
n = int(input("Enter number of Rectangle: "))
for i in range (0,n):
    length1, width1 = map(float,input("Enter Edge:").split(","))
    tmp = Rectangle(length1,width1)
    list_rectangle.append(tmp)
    
#Find max perimeter of rectangle
max_perimeter = 0
max_rectangle = None
for item in list_rectangle:
    if(item.Perimeter()> max_perimeter):
        max_perimeter = item.Perimeter()
        max_rectangle = item
print("Max Perimeter Rectangle is: ")
print(max_rectangle.to_string(),"Perimeter: ",max_perimeter)
