# APPEND_METHOD
# We can add only one value to the list and if we need more so we write the method again.
list = [0, 1,3,5,7]
list.append(9)
list.append(10)
print(list)

# SORT_METHOD
# Sorting is possible in two ways like ascending order and descending order
# ASCENDING_ORDER
list.sort
print(list)
# DESCENDING_ORDER
list.sort(reverse=True)
print(list)
# We can simply do this with alphabetical order also
letters = ['A', "B", "C", "D", "E",]
letters.sort
print(letters)
letters.sort(reverse=True)
print(letters)

# REVERSE_METHOD
# This reverse the whole list. Lets understand with example
Num = [1, 2, 3, 4, 5, 6, 7, 8, 9]
Num.reverse()
print(Num)

# INSERT_METHOD
# This is some how similar to the append method
# but in this we add new element on some particular place and that other will remove.
Name = [0,7,3,8,8,3,4,7,2,1]
Name.insert(5,3 )
print(Name)

# REMOVE_METHOD
# Removes the element from the list which we want to remove But from its first occurrence place.
List1 = [1, 3, 5, 7, 9, 1]
List1.remove(1)
print(List1)

# POP_METHOD
# this is also a remove method but it removes from the particular space. Understand with examples.
List2 = [2, 5, 3, 6, 7,1,9]
List2.pop(3)
print(List2)