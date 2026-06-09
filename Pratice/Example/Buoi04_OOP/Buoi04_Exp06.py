class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def info(self):
        return f"person[name={self.name}, age={self.age}]"
    
class Student(Person):
    def __init__(self,id, name, age):
        super().__init__(name, age)
        self.id = id
    def info(self):
        return f"person[id={self.id},{super().info(self)}"

p1= Person("Nguyen Van A",46)
s1 = Student(1,"Huang Guo Hui",20)

print(p1.name," ",p1.age)
print(s1.id," ",s1.name," ",s1.age)

