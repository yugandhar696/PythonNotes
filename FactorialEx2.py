#Program for Finding Factorial of a Number
#FactorialEx2.py
n=int(input("Enter How Many Natural Nums Product u want:"))
if(n<0):
    print("{} is Invalid Input".format(n))
else:
    fact=1
    for i in range(n,0,-1):
        fact=fact*i
    else:
        print("-"*50)
        print("\t\t{}!={}".format(n,fact))
        print("-" * 50)
