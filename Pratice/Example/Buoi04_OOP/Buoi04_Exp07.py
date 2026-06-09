class Dog: 
    def __init__(self):
        self.__name = "Becgie"

    def GetName(self):
        return self.__name
    
    def SetName(self,value):
        self.__name = value
    
    def Infor(self):
        print(self.__name)

dog1 = Dog()
print(dog1.GetName())

dog2 = Dog()
dog2.SetName("Pug")
dog2.Infor()
