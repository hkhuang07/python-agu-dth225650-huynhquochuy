class Order:
    def __init__(self,items):
        self.items = items

    #overload the + operator
    def __add__(self, self1):
        x = self.items + self1.items
        return x

    def __gt__(self,self1):
        if self.items < self1.items:
            return True
        else:
            return False

order1 = Order([1,2,3,4,5,6])
order2 = Order([10,20,30])

print("Order1 + Order2=", order1 + order2)
print("Order1 > Order2=", order1 > order2)

