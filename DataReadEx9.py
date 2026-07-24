#Program for Calculating Simple Interest
#DataReadEx9.py
p=float(input("Enter Principle Amount:"))
t=float(input("Enter Time:"))
r=float(input("Enter Rate of Interest:"))
#Cal si and total amount to pay
si=(p*t*r)/100
totamt=p+si
print("*"*50)
print("Simple Interest calculations")
print("*"*50)
print("\tPrinciple Amount:{}".format(p))
print("\tTime:{}".format(t))
print("\tRate of Interest:{}".format(r))
print("\tSimple Interest={}".format(si))
print("\tTotal Amount to pay={}".format(totamt))
print("*"*50)