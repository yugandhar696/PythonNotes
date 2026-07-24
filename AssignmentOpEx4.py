#Program for accepting Two Integer  Values and Swap them
#AssignmentOpEx4.py
a,b=int(input("Enter Value of a:")),int(input("Enter Value of b:"))
print("-"*50)
print("\tOriginal Value of a={}".format(a))
print("\tOriginal Value of b={}".format(b))
print("-"*50)
#Swapping Logic
a=a*b
b=a//b
a=a//b
print("\tSwapped Value of a={}".format(a))
print("\tSwapped Value of b={}".format(b))
print("-"*50)
