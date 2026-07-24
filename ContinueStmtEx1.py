#Program for Demonstrating continue statement.
#ContinueStmtEx1.py
s="PYTHON"
print("By using for Loop")
for ch in s:
    print("\t{}".format(ch))
else:
    print("i am from else part of for Loop")
print("-------------------------------------------")
#My Req to display   PYTHN
print("By using for Loop")
for ch in s: # s="PYTHON"
    if(ch=="O"):
        continue
    print("{}".format(ch),end="")
else:
    print()
    print("i am from else part of for Loop")
print("-------------------------------------------")

