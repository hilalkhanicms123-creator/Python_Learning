# search for the number x in tuple using for loop.

Y = (1, 4, 100, 9, 16, 25, 36, 49, 64, 81, 100)
X = 100
i = 0
for el in Y :
    if(el == X) :
        print("Number found at index", i)
    i += 1
