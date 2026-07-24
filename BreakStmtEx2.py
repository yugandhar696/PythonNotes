#Program for Demonstrating the Need of break Keyword
#BreakStmtEx2.py
s="PYTHON"
print("By Using while Loop")
i=0
while(i<len(s)):
    print("\t{}".format(s[i]))
    i=i+1
else:
    print("I am from else part of while loop")
#My Req today is to display PYTH without using Indexing and Slicing.
print("-------------------------------------------")
i=0
while(i<len(s)):  # s="PYTHON"
    if(s[i]=="O"):
        break
    print("{}".format(s[i]),end="")
    i=i+1
else:
    print("I am from else part of while loop")
print("\nOther Statements in program")
