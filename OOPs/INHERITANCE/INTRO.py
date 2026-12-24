# INHERITANCE; When a class takes some properties(Attributes) From another class such is call inheritance.
# The class which takes is called child/derived class and the other is parent class

class Car :
    @staticmethod
    def start ():
        print("Car Started...")
    @staticmethod
    def stop ():
        print("Car Stopped")
   
class ToyotaCar(Car) :
    def __init__(self, name, colour) :
        self.name = name
        self.colour = colour

car1 = ToyotaCar("PRIUS", "BLACK")
car1.start()
print(car1.colour, car1.name)
# print(car1.name)
car1.stop()