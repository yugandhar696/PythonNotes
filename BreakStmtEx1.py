#Program for Demonstrating the Need of break Keyword
#BreakStmtEx1.py
s="PYTHON"
print("By Using for Loop")
for ch in s:
    print("\t{}".format(ch))
else:
    print("I am from else part of for loop")
#My Req today is to display PYTH without using Indexing and Slicing.
print("-------------------------------------------")
for ch in s:  # s="PYTHON"
    if(ch=="O"):
        break
    print("{}".format(ch),end="")
else:
    print("I am from else part of for loop")
print("\nOther Statements in program")
