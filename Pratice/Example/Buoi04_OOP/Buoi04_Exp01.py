""""
    OOP:
        Class:
        Object:
    Class: 
        Attribultes
        Methods -> Instance
    Properties:
        Inheritance
        Polymorphise
        Encapsulation
        Abstraction
"""
class BusinessCompany:
    def __init__(self,name,department,location):
        self.name=name                        #set private variable
        self.department=department
        self.location=location
    """"
    def Getname(sefl):
        return seft.__name
    def Setname(seft2):
        return seft.__name
    """

    def SendImportRequest(self):
        print("Import Request has been send")

    def CreateTheInvoice():
        print("Printed Invoice")

    def Bill():
        print("The has been paid")
    
    def PrintBill():
        print("Invoice has been printed")    
    
class CoffeeStore(BusinessCompany):
    def __init__(self, name, department, location, feature):
        super().__init__(name, department, location)
        self.__feature=feature

    def getFeature(self):
        return self.__feature
    
    def setFeature(self, value):
        self.__feature = value


    def Prepare_Food_Drink(self):
        print("Drinks are being prepared")


class Restaurant(BusinessCompany):
    def __init__(self, name, department, location, feature):
        super().__init__(name, department, location)
        self.__feature = feature
    
    def Prepare_Food_Drink(self):
        print("Foods are being cooked")

    def getFeature(self):
        return self.__feature
    def setFeature(self, value):
        self.__feature = value

def main():
    cf = CoffeeStore("Coffee_Store","Coffee","Long Xuyên City","Sell Drinks", )
    print(cf.name," ",cf.department," ",cf.location," ",cf.getFeature())
    res = Restaurant("MARINA_restaurant","Restaurant","Long Xuyên City","Sell Drinks")  
    print(res.name," ",res.department," ",res.location," ",res.getFeature())
main()

 

