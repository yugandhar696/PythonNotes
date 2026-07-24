#Program for accepting a Line of Text and d Reverse It without using Extended Slicing
#LineIntoReverseWithOutSlicing.py
line=input("Enter Line of Text:")# line=PYTHON
rs=""
for i in range(len(line)-1,-1,-1):
    rs=rs+line[i]
else:
    print("Given String={}".format(line))
    print("Reverse String={}".format(rs))
