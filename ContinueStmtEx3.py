#Program for Demonstrating continue statement.
#ContinueStmtEx3.py
s="MISSISSIPPI"
print("By using for Loop")
for ch in s:
    print("\t{}".format(ch))
else:
    print("i am from else part of for Loop")
print("-------------------------------------------")
#My Req to display   MPP
print("By using for Loop")
for ch in s: # s="PYTHON"
    if(ch=="S")or (ch=="I"):
        continue
    print("{}".format(ch),end="")
else:
    print()
    print("i am from else part of for Loop")
print("-------------------------------------------")

