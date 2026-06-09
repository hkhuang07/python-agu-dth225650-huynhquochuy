class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display(self):
        print("Name: ",self.name,"\nAge",self.age,"\n")

class Student(Person):
    def __init__(self, name, age,section):
        super().__init__(name, age)
        self.section = section

    def display(self):
        print("Name: ",self.name,"\nAge",self.age,"\nSection: ",self.section,"\n")

p = Person("Tomas Wild", 37)
p.display()
s = Student("Albert", 23,"Mathematics")
s.display()