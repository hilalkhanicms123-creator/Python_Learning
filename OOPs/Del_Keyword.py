# Del_Keyword; This keyword is used delete an object or some of the attributes of the object.

class Student :
    def __init__(self, Name, Marks) :
        self.name = Name
        self.marks = Marks

s1 = Student("HylalAhmyd", 99)
print(s1.name)   #It will print the student name
del s1.name      #it will delete the attribute name
print(s1.name)   #If i want to print the name again so it will not print the name because it already deleted...
