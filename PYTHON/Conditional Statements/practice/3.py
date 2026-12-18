# Write a programme to check the greatest of three numbers entered by the user

A = int(input("Enter First Number : "))
B = int(input("Enter Second Number : "))
C = int(input("Enter Third Number : "))

if(A >= B and A >= C):
    print("A is greater number")
elif(B >= C):
    print("B is grater number")
else:
    print("C is greater number")