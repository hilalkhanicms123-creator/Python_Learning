# Write a function to find the factorial of number n

def Factorial(n) :
    Fact = 1
    for el in range(1, n+1) :
        Fact *= el
    print(Fact)
Factorial(5)
