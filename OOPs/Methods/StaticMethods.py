# STATIC_METHODS:
#        Those methods that don't use the self parameter.
#        this method works at class level.

# How it works a class level??
# lets understand.
# when we create a method and dont pass the self variable and call it in object so the compiler will throw error.
# but if we use a decorator @staticmethod so it cant throw error

class Student :
    def __init__(self):
        pass
    @staticmethod   #this is called decorator...
    def hello() :
        print("Hello 🚩")

s1 = Student
s1.hello()