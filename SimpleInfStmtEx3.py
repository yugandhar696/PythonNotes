#program for accepting Two Numerical values and Find Biggest
# and Check for Equality.
#SimpleInfStmtEx3.py
a=float(input("Enter Value of a:")) # a=100
b=float(input("Enter Value of b:")) # b=10
if(a>b):
    print("Max({},{})={}".format(a,b,a))
if(b>a):
    print("Max({},{})={}".format(a,b,b))
if(a==b):
    print("Both Values are Equal")
print("Program Execution Completed")

