#Program for Generating  even Numbers within n where N is +Ve
#ForLoopEx4.py
n=int(input("Enter How Many Even Numbers u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("--------------------------------------")
    print("Even Numbers within {}".format(n))
    print("--------------------------------------")
    for v in range(2,n+1,2):
        print("\t{}".format(v))
    else:
        print("--------------------------------------")
