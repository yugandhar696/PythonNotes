#Program for Generating  N to 1 Numbers where N is +Ve
#ForLoopEx3.py
n=int(input("Enter How Many Numbers u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("--------------------------------------")
    print("Numbers from {} to 1".format(n))
    print("--------------------------------------")
    for v in range(n,0,-1):
        print("\t{}".format(v))
    else:
        print("--------------------------------------")
