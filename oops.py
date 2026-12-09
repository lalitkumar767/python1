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


#create object 'tarzab' of human class and display it's information using display_info() function.

class Human:

    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("City:", self.city)

tarzan = Human("Tarzan", 21, "Jaipur")    # Creating object

tarzan.display_info()


#using the 'del' keyword to delete the "address" property of the "tarzan" object.
class Human:

    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address

tarzan = Human("Tarzan", 21, "Jaipur")

print(hasattr(tarzan, "name"))
print(hasattr(tarzan, "age"))
print(hasattr(tarzan, "address"))
print(hasattr(tarzan, "salary"))

#let's create a    class with the properties -model, brand, fuel_type, and price. and also add two methodes: one to display the car's details and another 
# to calculate the car's price after applying a discount.

class Car:

    def __init__(self, model, brand, fuel_type, price):
        self.model = model
        self.brand = brand
        self.fuel_type = fuel_type
        self.price = price

    def display_details(self):
        print("Model:", self.model)
        print("Brand:", self.brand)
        print("Fuel Type:", self.fuel_type)
        print("Price: ₹", self.price)

    def calculate_discount(self, discount):
        final_price = self.price - (self.price * discount / 100)
        print("Discount:", discount, "%")
        print("Final Price: ₹", final_price)

car1 = Car("Fortuner", "Toyota", "Diesel", 5500000)

car1.display_details()

car1.calculate_discount(10)

#single inheritance

class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

# Creating objects
animal = Animal()
dog = Dog()

animal.speak()
dog.speak()
dog.bark()

#multiple inheritance
class flyer:
    def fly(self):
        print("Flying")

class Bird(flyer):
    def __init__(self, name):
        self.name = name

    def describe(self):
        print("Name:", self.name)

# Creating object
bird = Bird("Eagle")

# Calling methods
bird.fly()
bird.describe()

#multilevel inheritance
class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

class Puppy(Dog):
    def weep(self):
        print("Puppy weeps")

# Creating objects
animal = Animal()
dog = Dog()
puppy = Puppy()

animal.speak()
dog.speak()
dog.bark()
puppy.speak()
puppy.bark()
puppy.weep()

#hierarchical inheritance
class Animal:

    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


class Cat(Animal):

    def sound(self):
        print("Cat says Meow")


class Cow(Animal):

    def sound(self):
        print("Cow says Moo")


# Creating objects
d = Dog()
c = Cat()
w = Cow()

d.eat()
d.bark()

c.eat()
c.sound()

w.eat()
w.sound()