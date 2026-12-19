# Dictionary are used to store data in 'KEY : VALUE' form.
Dict = {
    "Agra" : "A village in northern-south side of pakistan located in the KPK",
    12 : "A Number",
    "Tup" : "You can makes tuples and lists also",
    "Mutation" : "Mutation mean change and is possible in dictionary",
    "Variables" : "You can make almost all kind of data types",
    "List" : [12, 34, 67,45, 98, 65],
    "tuple" : ("Khan", "IMRAN", 34, 76, 63),
    "Boolean" : True,
    "DataTypes" : "You can store any kind of data type",
}
print(type(Dict))

# PROPERTIES
# Dictionary have some properties like
# UnORDERED; There is no such indexing are numbering in dictionary like "TUPLES" "STRING" etc
# MUTATION; There is change possible in it
# DUPLICATE_KEYS; see in upper like you cant make a key with same name in same dictionary again and again

# ACCESS_TO_PARTICULAR_KEY
print(Dict["Agra"])
# & there will be error comes in the return if we pass a key which didn't exist in the Dictionary.

# REPLACING
# If we want to replace a key value with another value so we simply do
Dict["Agra"] = "Hilal's Village"
print(Dict)

# ADDITION_OF_ANOTHER_KEY
# & if we want to add another key it is also so simple
Dict["MyVillage"] = "Agra"
print(Dict["MyVillage"])

# & if we want to create a key value with the same name in dictionary so python
# wil overwrite and asighn the previous value pair to the key

# if we want to create a null or empty dictionary simple is that
null_dict = {}
print(null_dict)
# if you want to add some values to that null dictionary
null_dict["Name"] = "Bloody"
print(null_dict)

# NESTED_DICTIONARY;
# When we a dictionary in another dictionary this simply called nested dictionary. I-E
Student = {
    "Name" : "Tahseen",
    "Semester" : 4,
    "Subjects" : {
        "Physics" : 33,
        "Chemistry" : 98,
        "Biology" : "Fail"
    }
}
print(Student)    #Print the whole student dictionary
print(Student["Subjects"]["Biology"])     #prints the nested(Subjects) dictionaries Biology key.

# DICTIONARY_METHODS:
#(1). dict.keys(); this method returns all the keys present in the main dictionary. i-3
University = {
    "Departments" : 15,
    "professor" : "More then 50",
    "Clerks" : "Many",
    "Sweepers" : 35,
    "VC" : "Dr_Sadiq_Khattak"
}
print(University.keys())
# And if we want to print it in list form then simply we do this
print(list(University.keys()))
# And if we want to calculate the length so simply do this
print(len(list(University.keys())))

# (2).  Dict.Values();
# Return all values.
Collage = {
    "Teachers" : "Almost 30",
    "Principle" : "Retired Colonel",
    "Subjects" : "About 6"
}
print(Collage.values())
print(University.values())
print(list(Collage.values())) #convert the dictionary to list.
print(list(University.values())) #same here

# (3). Dict.items();
# Return all the values and keys in pair form. I-E;
School = {
    "Teacher" : "Yes",
    "Off" : "Only Sunday",
    "On" : "All week except Sunday",
}
print(School.items())
# When you want to print all data in list form
pairs = list(School.items())
print(pairs)
# if we want to access the particular key and its value so simple is that
print(pairs[0])

# (4) Dict.get()
# Return the value of the key which we want.
# But this work is also done is simply.
Ihtisham = {
    "Men" : "Good",
    "Health" : "10/10",
    "Study_Level" : "Almost Good"
}
print(Ihtisham["Health"])  #if we pass some key which is not existed in the dictionary it return error
print(Ihtisham.get("Study_Level")) #if we pass some key which is not existed then it will not return error but None
print(Ihtisham.get("None"))
print(Ihtisham.get("You"))

#(5) Dict.Update()
# This will add new key and their value to the dictionary.
Pakistan = {
    "Cities" : "Islamabad, Peshawar, Lahore, Quetta, Karachi",
    "capital" : "Islamabad",
    "COAS" : "Syed Asim Munir"
}
Pakistan.update({"FATHER OF PAKISTAN" : "IMRAN KHAN🔥"})
print(Pakistan)
# & if you want to store MULTIPLE keys and values then you have to asighn it to variable
Dict_New = {"Prime Minister" : "IMRAN KHAN🔥", "CM KPK" : "Sohail Afridi"}
Pakistan.update(Dict_New)
print(Pakistan)
# & if we add a key which is already existed then it will update if the value is changed
# then it will return the updated value. I-E;
Pakistan.update({"Capital" : "Karachi"})
print(Pakistan)
Dict_old = {"Capital" : "Karachi"}
Pakistan.update(Dict_old)
print(Pakistan)
#These are the most common used methods in python coding

#SETS in Python;
# Sets are the collection of the unordered items. It means it have no such indexing or numbering like in string etc
# Each element in the set is unique and immutable.
#UNIQUE; "it means when a value/item uses more then one time it will return once".
#IMMUTABLE; "it means there is no change"
# There is one thing which is to be clear that set's are mutable but the element inside the set is not mutable.
# Which values are possible to store in set
# Boolean, String, Float, Integer, Tuple
# But values like list and dictionary is not possible to store in the set because they are mutable
# Example
Num = {1,2,3,4,3,5,2,7,5,}
print(Num)
print(type(Num))
print(len(Num))

# Empty_Set
set1 = set()
print(set1)
print((type(set1)))

# METHODS_IN_SETS
# (1). set.add()
# this method is used to add new elements to the set. i-e;
set2 = {1,2,3,4}
set2.add("HYLAL AHMYD")
set2.add("Tahseen Ullah")
set2.add((9,8,7,3,5,87,98,85))
print(set2)

# (2). set.remove()
# This method is used to remove the element from the set
set2.remove("HYLAL AHMYD")
print(set2)

# NOTED;
# This should be noted that if we want to add list in the set then it will return error and shows
# UNHASHABLE it means that that if we store it has some hash value but if we add list or dictionary
# So they are mutable then their hash value also changes so thats why we can't add list and dictionary in the set

# (3). set.clear;
# It empties the set.
set2.clear()
print(set2)

# (4). set.pop()
# It randomly pop/simply mean pick a element from the set
set3 = {1, "!", 3, 5, "#", "$"}
print(set3.pop())
print(set3.pop())
print(set3.pop())

# (5). set.union(set2);
# It will return those value from the sets which are unique in both sets
# Combine both set values and return new values.
set4 = {1, 3, 2, 7, 4}
set5 = {5, 6, 8, 9, 0}
print(set4.union(set5))

# (6). set.intersection();
# It will return those values from the set which are common in both sets
set6 = {1, 3,5,7,8,9}
set7 = {2,4,6,8,3,1}
print(set6.intersection(set7))