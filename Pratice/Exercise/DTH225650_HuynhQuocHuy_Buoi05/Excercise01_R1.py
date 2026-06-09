class Staff:
    def __init__(self, role, dept, salary):
        self.role = role
        self.dept = dept
        self.salary = salary
    
    def show_details(self):
        print(f"Role: {self.role}\nDept: {self.dept}\nSalary: {self.salary}")

class Teacher(Staff):
    def __init__(self,name ,age, role, dept, salary):
        super().__init__(role, dept, salary)
        self.name = name
        self.age = age
    def show_details(self):
        print(f"Name: {self.name}\nAge: {self.age}")
        super().show_details()
               
teacher = Teacher("Raj", 28, "Teacher","Scient",25000)
print("Using __dict__:")
print(teacher.__dict__)
print("Using show_details:")
teacher.show_details()