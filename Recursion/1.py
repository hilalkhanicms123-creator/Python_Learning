# write a recursive function to calculate the sum of first natural numbers

def natural(n) :
    if (n == 0) :
        return 0

    return natural(n - 1) + n

sum = natural(9)
print(sum)