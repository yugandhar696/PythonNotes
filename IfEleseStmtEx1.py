#program for accepting Two Numerical values and Find Biggest
#IfEleseStmtEx1.py
a=float(input("Enter Value of a:")) # a=100
b=float(input("Enter Value of b:")) # b=10
if(a>b):
    print("Max({},{})={}".format(a,b,a))
else:
    if(b>a):
        print("Max({},{})={}".format(a, b, b))
    else:
        print("Both Values are equal")
    print("i am from Inner if..else statement")
print("i am from outer if..else statement")