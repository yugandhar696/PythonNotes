#Program for Generating 1 to N Numbers where N is +Ve
#ForLoopEx2.py
n=int(input("Enter How Many Numbers u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("--------------------------------------")
    print("Numbers within:{}".format(n))
    print("--------------------------------------")
    for v in range(1,n+1):
        print("\t{}".format(v))
    else:
        print("--------------------------------------")
