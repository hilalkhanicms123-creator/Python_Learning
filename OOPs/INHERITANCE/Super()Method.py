# SUPER() METHOD;
#            This method is used to access the methods of the parent class

class Car :                   #THIS IS A CLASS

    def __init__(self, Name, Model, Type):  #THIS IS A CONSTRUCTOR
        self.name = Name
        self.model = Model
        self.type = Type


    @staticmethod
    def Start() :
        print("The Car has been Started...")
    @staticmethod
    def Stop() :
        print("The car has been Stopped")


class TOYOTA(Car) :
    def __init__(self,Company, Type, Name, Model) :
        super().Start
        super().__init__(Type, Name, Model)
        self.company = Company
        super().Stop



car1 = TOYOTA( "Toyota","Hybrid", "Prius", "2026")         #OBJECT for class TOYOTA
car1.Start()
print("Its engine no is 3465")
print("The Car Model is ", car1.model)

print("The Type is ",car1.type)
print("The Name of Car is",car1.name)
print("Manufacture by ",car1.company)
car1.Stop()