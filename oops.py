class Car:
    def __init__(self,brand,color):    #run automatically when you create an object
        self.brand = brand
        self.color = color

    def describe(self):
        print(self.color, self.brand)

car1 = Car("Toyota","red")
car2 = Car("Honda", "blue")
car1.describe()
car2.describe()
print(car2.color)