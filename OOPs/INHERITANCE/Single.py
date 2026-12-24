# SINGLE level Inheritance;

class Car:
    @staticmethod
    def COLOUR() :
        print("The Colour Is BLACK")
    @staticmethod
    def MODEL() :
        print("New 2027 Model")

class MERCEDES (Car) :
    def __init__(self, NAME, Type) :
        self.name = NAME
        self.type = Type

car1 = MERCEDES("Mercedes E_1206", "Petrol")
car1.COLOUR()
car1.MODEL()
print(car1.name)
print(car1.type)

# This is all about single level inheritance...