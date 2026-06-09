class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

p1 = Person("John",36)
p2 = Person("Huy",20)

print(p1.name,"\t",p2.name)
print(p1.age,"\t",p2.age)
del p1.age
print(p1.__dict__)
print(p2.__dict__)


