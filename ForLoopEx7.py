#Program for Generating  Odd Numbers In reverse Order
#ForLoopEx7.py
n=int(input("Enter a Number for Generating Mul table:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("--------------------------------------")
    print("Mul table for {}".format(n))
    print("--------------------------------------")
    for i in range(1,11):
        print("\t{} x {} = {}".format(n,i,n*i))
    else:
        print("--------------------------------------")
