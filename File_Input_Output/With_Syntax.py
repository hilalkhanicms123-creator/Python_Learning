# the with syntax make the file i/o simple
# lets understand...
# how to read through with syntax

with open("you.txt", "r") as f:
    data = f.read ()
    print(data)

# Now how to write through with syntax
with open("you.txt", "w") as f:
    f.write("Something New Coming")