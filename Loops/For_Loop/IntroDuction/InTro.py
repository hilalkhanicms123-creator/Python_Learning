# FOR_LOOP;
# For loop is used for sequential traversal. For traversing list, Strings, Tuples etc...
# 1. Traversing the list
list = [1, 2, 3, 4, 3, 3, 2, 43,23,]
for el in list :
    print(el)

# 2. Traversing the string
str = ("HYLALAHMYD")
for el in str :
    print(el)

# 3. Traversing the Tuple
tup = (1, "HYLALAHMYD", 3, 23, 100, 76, 87, 89, 98)
for el in tup :
    print(el)


# FOR_LOOP with ELSE
str1 = ("IMRAN KHAN")
for el in str1 :
    print(el)
else :                   #Else is completely optional but its main work is there in which we use break
    print("END OF CODE")
# Understand with example;
for el in str1 :
    if (el == 'z') :
        print("z-Found")
        break
    print(el)
else :
    print("End")