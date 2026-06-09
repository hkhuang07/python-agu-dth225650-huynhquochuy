class Students:
    #initialize the attributes
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    
    def print_student(self):
        print(f"Name: {self.name}\nAge: {self.age}\nGrade: {self.grade}")
    
#Create object
raj = Students('Raj',16,'11th')
raj.print_student()