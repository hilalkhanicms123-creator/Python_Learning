# Create a new file "practice.txt" using python. Add the following data in it:

# Hi everyone
# We are learning File I/O
# Using Java
# I like programming in Java

# Step 1 -> lets create a file first.

f = open("Practice.txt", "w")
data = f.write("Hi everyone\nWe are learning File I/O\nUsing Java\nI like programming in Java")
f.close()
