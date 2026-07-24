#Prohram for accepting a value and Decide weather It is even or odd for +ve Numbers
#SimpleInfStmtEx6.py
n=float(input("Enter a Value:"))
if(n>0) and (n%2==0):
    print("{} is Even".format(n))
if(n>0) and (n%2!=0):
    print("{} is odd".format(n))
if(n<0):
    print("{} is invalid Input".format(n))

