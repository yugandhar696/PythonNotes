#program for accepting Value and Decide whether It is Palindrome or Not
#IfEleseStmtEx2.py
value=input("Enter the Value:")
if(value==value[::-1]):
    print("'{}' is Palindrome".format(value))
else:
    print("'{} is Not Palindrome".format(value))


