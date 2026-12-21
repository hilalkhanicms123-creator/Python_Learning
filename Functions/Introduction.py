# FUNCTIONS;
        # Block of statement that performs specific task.
# def func_name(param1, param2)   we have to write function name and in parenthesis there is parameter passed:
# FUNCTION_CALL;
# then in the last we have to call the function and for that we have to write the name of the function and passed some arguments inside it.
# This is a simple function used for the addition an lets breakdown it to understand.
def sum_calculation (a, b) : # def-> FUNCTION.. sum_calculation-> Variable.. (a , b)-> Parameters.
    return a + b   #Returning the addition. return->keyword.. a+b->Arguments
sum = sum_calculation(12, 45) #sum-> it is a variable in which we store the return value
print(sum)  #Simply call the sum.

def Multiplication_Calculation(a, b, c) :
    return a*b*c
Multiplication  = Multiplication_Calculation(3, 5, 7)
print(Multiplication)

# lets create a function which prints Hello
def Wel_World() :
    print("HELLO WORLD")
Wel_World()

# There is something which is completely optional in functions.
# PARAMETERS-> passing parameters into function is optional.
# RETURN-> Return key word use is also optional.
# That's clear from the upper example.

# There is one thing another to understand is -> if we dont use return keyword then in its return none is come
output = Wel_World()
print(output)

# lets create a function which returns average of three values

def Average (X, Y, Z) :
    Sum = X + Y + Z
    Ave = Sum / 3
    print(Ave)
    return (Ave)
Average(3, 5, 7)
