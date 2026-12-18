Marks = int(input("Enter Your Marks :"))

print("---RESULT CARD---")
print("Your Marks Is :", Marks)

if(Marks >= 90):
    print("Your Grade Is A")
elif(Marks >= 80 and Marks < 90):
    print("Your Grade Is B")
elif(Marks >= 70 and Marks < 80):
    print("Your Grade Is C")
elif(Marks >= 60 and Marks < 70):
    print("Your Grade Is D")
else:
    print("You Are Fail")

print("---THANK YOU---")
