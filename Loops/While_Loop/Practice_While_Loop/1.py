# While loop examples
# PRINT THE MULTIPLICATION TABLE OF a NUMBER N;
N = 3
i = 0
while(i <= 10) :
    print(i * N, "TABLE OF 3")
    i += 1
print("CODE ENDED")
# & if we want the table of any other number so we place that number of  N=3.
# And we can also take it from user input.

X = int(input("Enter the number you want table up to 10 :"))
i = 0
while( i <= 10) :
    print(X * i)
    i += 1
print("This is your table")