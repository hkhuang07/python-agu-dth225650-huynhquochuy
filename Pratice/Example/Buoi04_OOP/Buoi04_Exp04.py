class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def info(self):
        return f"Person[name={self.name},age={self.age}]"
    
class Person1():
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def info(self):
        return f"Person[name={self.name},age={self.age}]"
    
p1 = Person("Nguyen Van A",20)
p2 = Person1("Nguyen Van A",21)
print(p1.info())
print(p2.info())
