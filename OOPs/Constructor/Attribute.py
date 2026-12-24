# ATTRIBUTES:
            #All the data/variable we store for the object is called attributes
# there comes two types of attributes
# the first one is
# INSTANCE_ATTRIBUTE:
                #let suppose we have a class(STUDENT) and we create an object for that(s1, s2, s3, s4)
                #They have "Names" which will be different for all objects so it is called instance attribute
# CLASS_ATTRIBUTE:
                # Which is same for all objects.

class University :
    Uni = "University Of Engineering & Technology Peshawar"
    def __init__(self, Name, Department, Batch):
        self.name = Name
        self.department = Department
        self.batch = Batch
student= University("Hilal Khan", "Computer Science", "2024-2028")
# print(student.name)
# print(student.department)
# print( student.batch)
# print(student.Uni)
Details_Student1 = f"{student.Uni}\n{student.name}\n{student.department}\n{student.batch}"
# prints details of student all at once and'f' '\n' use this for all details to print in row by row
print(Details_Student1)
Student2 = ("Abid Ur Rehman", "Civil Engineering",)
