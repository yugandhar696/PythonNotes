#program for Generating 1 to N Mul Tables where n is =ve
#InnerLoopEx5.py
n=int(input("Enter How Many Mul Tables u want:"))
if(n<=0):
    print("{} is Invalid Input".format(n))
else:
    for num in range(1,n+1): # Outer Loop Supply the Number to Inner Loop
        print("-----------------------------------------")
        print("\tMul Table for:{}".format(num))
        print("-----------------------------------------")
        for i in range(1,11): # Inner Loop generates Mul Table
            print("\t\t{} x {} = {}".format(num,i,num*i))
        else:
            print("-----------------------------------------")


