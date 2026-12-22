# Write a function to search for word "Learning" if exists.
with open("practice.txt", "r") as f:
    data = f.read()
    if (data.find("Learning")) :
        print("found")
    else:
        print("Not Found")