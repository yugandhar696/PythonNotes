#Program for Demonstrating the Need of break Keyword
#BreakStmtEx3.py
s="MISSISSIPPI"
for ch in s:
    print("\t{}".format(ch))
else:
    print("---------------------------------------")
#My Req is to display  MISS without using Indexing and Slicing
ictr=0
for ch in s: # s="MISSISSIPPI"
    if(ch=="I"):
        ictr+=1
        if(ictr==2):
            break
    print("{}".format(ch),end="")
else:
    print("---------------------------------------")
print()
print("********************************************")