#Program for Eliminating Duplicates from Line of Text without using set()
#RemoveDuplicatesEx2.py
line=input("Enter Line of Text:") # Line="MISSISSIPPI
lst=list() # empty list for placing Unique Values
for ch in line:
    if ch not in lst:
        lst.append(ch)
else:
    print("Given Line=",line)
    print("Unique Values=","".join(lst))

