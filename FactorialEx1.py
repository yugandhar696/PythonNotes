#Program for Finding Factorial of a Number
#FactorialEx1.py
n=int(input("Enter How Many Natural Nums Product u want:"))
if(n<0):
    print("{} is Invalid Input".format(n))
else:
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    else:
        print("-"*50)
        print("Factorial({})={}".format(n,fact))
        print("-" * 50)
