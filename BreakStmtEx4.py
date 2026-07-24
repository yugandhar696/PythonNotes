#Program for Demonstrating the Need of break Keyword
#BreakStmtEx4.py
s="MISSISSIPPI"
i=0
while(i<len(s)):
    print("\t{}".format(s[i]))
    i=i+1
else:
    print("---------------------------------------")
#My Req is to display  MISS without using Indexing and Slicing
ictr=0
i=0
while(i<len(s)): # s="MISSISSIPPI"
    if(s[i]=="I"):
        ictr+=1
        if(ictr==2):
            break
    print("{}".format(s[i]),end="")
    i=i+1
else:
    print("---------------------------------------")
print()
print("********************************************")