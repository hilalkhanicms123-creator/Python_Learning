#Normal Function
def show(n) :
    print(n)

X = int(input("Enter The Number You Want To Display :"))
show(X)

#Recursive Function
def Show(n) :
    if(n == -1) :
        return
    print(n)
    Show(n - 1)
Y = int(input("Enter the number for which you want recursive function : "))
Show(Y)