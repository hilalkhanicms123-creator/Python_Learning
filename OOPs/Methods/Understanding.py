class Teacher :
    def __init__(self,Name) :
        self.name = Name

    def Welcome(self) :
        print("Welcome To Coding", self.name)

teacher1 = Teacher("Mam Maria")
teacher1.Welcome()

# lets understand what we actually did here
# Methods are simply the functions of the object.

# I take a class and named it TEACHER and then I do the constructor part in which I passed some attributes
# Then after that the method comes and i named it Welcome and its compulsory to pass self in it
# then i take a object and named it teacher1 and print the constructor and then method

# Lets understand it with another example

class Home :
    def __init__(self, Rooms, Washrooms, Condition) :
        self.rooms = Rooms
        self.washrooms = Washrooms
        self.condition = Condition

    def Welcome(self) :
        print("Welcome To Home")

home = Home ("6", "4", "10/10")
details = f"{"Rooms :",home.rooms}\n{"Washroom :",home.washrooms}\n{"Condition :",home.condition}"
home.Welcome()
print(details)
print(type(details)) #OPTIONAL
print(len(details))  #OPTIONAL