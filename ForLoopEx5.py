#Program for Generating  Odd Numbers within n where N is +Ve
#ForLoopEx5.py
n=int(input("Enter How Many Odd Numbers u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("--------------------------------------")
    print("Odd Numbers within {}".format(n))
    print("--------------------------------------")
    for v in range(1,n+1,2):
        print("\t{}".format(v))
    else:
        print("--------------------------------------")
