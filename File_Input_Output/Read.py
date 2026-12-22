f = open(r"C:\Users\DELL\Desktop\PYTHON\File_Input_Output\Show.txt", "r")
data = f.read()
print(data)
f.close()

# lets understand what i have wrote in my code.
# 1. I write a function open in which i place the path of the folder which i want
# to access and then after semicolon i write r which is mode and it means that
# i want read the data present in the file
# there is 'r' in the start i use this because there is slash in the path of file
# and python used this for something else and threw error but when i write the r in the
# front it cant thr the error because
# i want to read the data of the file which is performed by the r i read in the begging
# and in the 3rd line i print the data
# and in the 4th i close the file

# additionally if want to the type of the data so simply i add the type function
f = open(r"C:\Users\DELL\Desktop\PYTHON\File_Input_Output\Show.txt", "r")
data = f.read()
print(data)
print(type(data))
f.close()

# Now if i want to print some kind of particular line so we simply do
f =open (r"C:\Users\DELL\Desktop\PYTHON\File_Input_Output\Show.txt", "r")
f.readline()
f.readline()
line3 = f.readline()
print(line3)
f.close()

# If we want to print some of the first character so we pass that number
f = open(r"C:\Users\DELL\Desktop\PYTHON\File_Input_Output\Show.txt", "r")
data = f.read(10)
print(data)
f.close()