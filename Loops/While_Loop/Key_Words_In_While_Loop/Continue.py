# It terminates the particular iteration.
# let's understand with example

i = 0
while i <= 5 :
    if i == 3 :
        i += 1
        continue
    print(i)
    i += 1
print("The 3 value skip in this loop")