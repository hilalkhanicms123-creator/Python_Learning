# Write a programme to enter marks of three subjects from user and store it in dictionary.
# Start with empty dictionary and add one by one.
# use subject name as key and marks as value.

Marks_Subject = {}
Marks_Subject ["Chemistry"] = 98
Marks_Subject ["Biology"] = 99
Marks_Subject ["Physics"] = 72

print(Marks_Subject)
# The Upper code was mine but not what ask in question.

Marks = {}
X = int(input("Enter PHYSICS marks :"))
Marks.update({"Physics" : X})
Y = int(input("Enter Your MATHEMATICS Marks :"))
Marks.update({"MATHEMATICS" : Y})
Z = int(input("Enter your ENGLISH marks :"))
Marks.update({"ENGLISH" : Z})
print(Marks)
print(type(Marks))