#  ABSTRACTION :
        # Hiding the implementation details of class and only showing the essential feature.

class Result :
    def __init__(self):
        paper_check = False
        Biology = False
        Chemistry = False
        Physics = False
    def Board(self) :
        print("Result Announced")
r1 = Result()
r1.Board()

# This is simple Abstraction example which hides the paper checking but only the result announced.