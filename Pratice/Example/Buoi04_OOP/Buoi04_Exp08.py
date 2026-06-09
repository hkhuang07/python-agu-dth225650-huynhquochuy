class Staff:
    def __init__(self,name, age, address):
        self.name = name
        self.age = age
        self.address = address

    def getName(self):
        return self.name
    def getAge(self):
        return self.age
    def getAddress(self):
        return self.address

    def ToString(self):
        return f"Name: {self.getName()}\nAge: {self.getAge()}\nAddress: {self.getAddress()}"

    def SalaryCaculation(self):
        pass
        
class ProductionStaff(Staff):
    def __init__(self, name, age, address,productQuantity):
        super().__init__(name, age, address)
        self.productQuantity = productQuantity
    
    def getProductQuantity(self):
        return self.productQuantity
    
    def ToString(self):
        return print(f"{super().ToString()}\nProduct Quantity: {self.getProductQuantity()}")
    
    def SalaryCaculation(self):
        return self.getProductQuantity * 5000

class DayLaborer(Staff):
    def __init__(self, name, age, address,numberOfWorkingDays):
        super().__init__(name, age, address)
        self.numberOfWorkingDays = numberOfWorkingDays
    
    def getnumberOfWorkingDays(self):
        return self.numberOfWorkingDays
    
    def ToString(self):
        return print(f"{super().ToString()}\nNumber of working days: {self.getnumberOfWorkingDays()}")
    
    def SalaryCaculation(self):
        return self.numberOfWorkingDays * 300000

class ManagementStaff(Staff):
    def __init__(self, name, age, address, salaryCoefficient, basicSalary):
        super().__init__(name, age, address)
        self.salaryCoefficient = salaryCoefficient
        self.basicSalary = basicSalary
    
    def getsalaryCoefficient(self):
        return self.salaryCoefficient
    def getbasicSalary(self):
        return self.basicSalary
    
    def ToString(self):
        return print(f"{super().ToString()}\nSalary Coefficient: {self.getsalaryCoefficient()}\nBasic Salary: {self.getbasicSalary()}")  
    def SalaryCaculation(self):
        return self.basicSalary*self.getsalaryCoefficient
def main():

    n = int(input("Enter number of Staff: "))
    listStaff=list()
    for i in range (0,n):
        staffTypes = int(input("Enter Staff Type: 1.Production Staff 2.Day Laborer 3.ManagementStaff "))
        if staffTypes == 1:
            name,age,address,productQuantity = map(str,input("Enter Staff Infomation: ").split(","))
            staffTemp = ProductionStaff(name,age,address,productQuantity)
            #listStaff.append(staffTemp)
            staffTemp.ToString()
            staffTemp.SalaryCaculation
        elif staffTypes==2:
            name,age,address,numberOfWorkingDays = map(str,input("Enter Staff Infomation: ").split(","))
            staffTemp = DayLaborer(name,age,address,numberOfWorkingDays)
            #listStaff.append(staffTemp)
            staffTemp.ToString()
            staffTemp.SalaryCaculation
        elif staffTypes==3:
            name,age,address,salaryCoefficient,basicSalary = map(str,input("Enter Staff Infomation: ").split(","))
            staffTemp = ManagementStaff(name,age,address,salaryCoefficient,basicSalary)
            #listStaff.append(staffTemp)   
            staffTemp.ToString()
            staffTemp.SalaryCaculation
        else:
            print("Your selection is invalid")          
main()  