# 'Find Function' finds the word in the string and if it is present in the string then it returns the
# The first its time and the value of it first index. i-e;

str = "This is python code"
print(str.find("i"))

# and we can also search a full word and it will return the first index. i-e;

str2 = "Tahseen pasha is a gentlemen and he don't know programming"
print(str2.find("programming"))

# And if we search for a word which is not present in the string so it will return -1. i-e;
str3 = "I am Human"
print(str3.find("Q"))
