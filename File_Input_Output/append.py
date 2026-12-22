# Append
# In this we add some thing new to the file while the old is remain not delete

f = open(r"C:\Users\DELL\Desktop\PYTHON\File_Input_Output\Me.txt", "a")
f.write("\n The one who save me from wolves in the jungle while every one left there alone")
f.close()

# if a write or append something to file which is not existed so the python automatically
# create that file

f = open("you.txt", "w")
f.close()