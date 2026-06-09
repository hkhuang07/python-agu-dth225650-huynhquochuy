import numpy as np
class Circle():
    def __init__(self,r):
        self.r = r
    
    def area(self):
        #pi = np.pi
        #return self.r*self.r*pi
        return self.r*self.r*3.14
    
    def perimeter(self):
        #pi = np.pi
        #return (self.r*2)*3.14
        return (self.r*2)*3.14
    
NewCircle = Circle(8)
print(NewCircle.area())
print(NewCircle.perimeter())       
