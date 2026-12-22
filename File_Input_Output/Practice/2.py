# Write a function that replaces the word"Java" with "Python"

f = open("Practice.txt", "r")
data = f.read()
print(data)

new_data = data.replace("Java", "Python")
print(new_data)

f = open("Practice.txt", "w")
f.write(new_data)