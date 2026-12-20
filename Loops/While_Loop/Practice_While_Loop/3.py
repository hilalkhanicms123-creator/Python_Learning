# Search for the number X in the tuple using loop
# (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# (1). If we want to simply return the list the we simply do

Nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
i = 0
while i < len(Nums) :
    print(Nums[i])
    i += 1
print("This is your tuple")

# But the main question is that we are searching for a particular value in tuple so we will use if statement there.

Num = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
x = 100
i = 0 #Initialization
while i < len(Num) :
    if(Num[i] == x):
        print("This is the index of", i)
    i += 1
print(Num)