# Create a Student class that takes marks and name of 3 objects as arguments in Constructor.
# Then create a method to print the average

class Student :
    def __init__(self, Name, Marks) :
        self.name = Name
        self.marks = Marks

    def calc_avg(self) :
        sum = 0
        for el in self.marks :
            sum += el
        print("Hi", self.name, "Your average score is :", sum/3)

s1 = Student("Alice", [99, 98, 100])
s1.calc_avg()