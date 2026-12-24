# Lets understand the __init__() function
# (1). If we dont create an init function in our programme so the it creates automatically...
# But now we will create it manually to understand it...

class University :
    Department = 16

    def __init__(self) :   #Constructor always takes a parameter(ya Argument) which is called self
                       #So it actually means that new object is to be created called self and simply it is the
                       #reference of the object.
        print("Adding New Department To DataBase...")

Dep = University()  #The parenthesis here are to call the constructor
print(Dep.Department)