# write a programme to check either the input list is palindrome or not
list1 = [1, 2, 2, 3]
copy_list1 = list1.copy()
copy_list1.reverse()

if (copy_list1 == list1):
    print("PALINDROME")
else:
    print("Not PALINDROME")
