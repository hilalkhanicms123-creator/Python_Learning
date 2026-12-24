# Lets understand the parameter self in the __init__() function

# Understand through simple example...
class Khan :
    name = "Pakhtoon"
    def __init__(self) :
        print("The Aura Of Name which have 'KHAN' is +999999")

N1 = Khan() # I didn't write anything but simply create the object but it will call the init function
# And print what is there in the init function.

class Hostel :  #--> Always remember that class name should start with capital latter.
    def __init__(self, Name):
        self.name = Name
        print("Don't know how to understand this fucking concept")

UET = Hostel("Turangzai")
print(UET.name)

# the self parameter is a reference to the current instance of the class, and is used to to access the variables
# That belongs to the class
# We can used other name then self but generally all programmers use self word.

# INSTANCE_OBJECT:
                #let suppose we have a class(STUDENT) and we create an object for that(s1, s2, s3, s4)
                #They have "Names" which will be different for all objects so it is called instance object