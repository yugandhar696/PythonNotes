#Program for Eliminating Duplicates from Line of Text by using set()
#RemoveDuplicatesEx1.py
line=input("Enter Line of Text:")
s=set(line)
print("Given Line=",line)
print("Unique values in Line=","".join(s))