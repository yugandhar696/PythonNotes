#program for accepting Value and Decide whether It is Palindrome or Not
#SimpleInfStmtEx4.py
value=input("Enter the Value:")
if(value==value[::-1]):
    print("'{}' is Palindrome".format(value))
if(value!=value[::-1]):
    print("'{} is Not Palindrome".format(value))


