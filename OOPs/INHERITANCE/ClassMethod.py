# before going to class method explanation we need to know about how to change attributes in the class
# Trying to understand it through simple example;

class Person :
    name = "Hilal Khan"

    def change_name(self, Name) :
        self.name = Name

p1 = Person()
p1.change_name("HYLAL AHMYD")
print(p1.name)
print(Person.name)

# What happened actually in upper code. understand it
# I created a class and named it "Person" and in that class i take variable(name) and store a name in it
# The i created an method and named it "change_name" and pass an attribute in it (Name) and then conventional code.
# the created an object "p1".
# & then we call method for "p1" and change named to "HYLAL AHMYD"
# Then i print name for p1 and it prints -> HYLAL AHMYD
# But when i print the person class name it prints -> (Hilal Khan) the old one
# The name doesn't changes


# The Following code demonstrates about the permanent change.
class Human :
    name = "Rustam"

    def change_Name(self, Name) :
        Human.name = Name

H1 = Human()
H1.change_Name("Muhammad Rustam")
print(H1.name)
print(Human.name)
# The Name Changes Completely in class also


# There is also another way to change the name
class Tribe :
    name = "AFRIDI"

    def change_tribe(self, name) :
        self.__class__.name = name

T1 = Tribe()
T1.change_tribe("UTMANKHAIL_TRIBE")
print(T1.name)
print(Tribe.name)


# CLASS_METHOD;
#         The Class method changes the name directly in the class.
class Engine :
    name = "Mercedes"

    @classmethod
    def change_Name (cls, name) :
        cls.name = name

E1 = Engine()
E1.change_Name("Bayerische Motoren Werke")
print(E1.name)