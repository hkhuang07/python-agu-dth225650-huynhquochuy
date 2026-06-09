class ExampleClass:
    def __init__(self, val = 1 ):
        self.first = val

    def set_second(self,val):
        self.second = val

example_obj1 = ExampleClass()
example_obj2 = ExampleClass(2)

example_obj2.set_second(3)

example_obj3 = ExampleClass(4)
example_obj3.third = 5

print(example_obj1.__dict__)
print(example_obj2.__dict__)
print(example_obj3.__dict__)