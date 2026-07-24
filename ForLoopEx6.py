#Program for Generating  Odd Numbers In reverse Order
#ForLoopEx6.py
n=int(input("Enter How Many Odd Numbers u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("--------------------------------------")
    print("Odd Numbers within {}".format(n))
    print("--------------------------------------")
    if(n%2==0):
        n=n-1
    for v in range(n,0,-2):
        print("\t{}".format(v))
    else:
        print("--------------------------------------")
