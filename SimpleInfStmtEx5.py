#Prohram for accepting a value and Decide weather It is +Ve OR 0-ve or 0
#SimpleInfStmtEx5.py
n=float(input("Enter a Value:")) # n= 12   -12   0
if(n>0):
    print("\t{} is +Ve".format(n))
if(n<0):
    print("\t{} is -Ve".format(n))
if(n==0):
    print("\t{} is Zero".format(n))
