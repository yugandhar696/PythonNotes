#Program for Reading the Key,value for dict and display those Values
#ReadDictValuesEx1.py
nop=int(input("Enter How Many Pairs of Values u have:"))
if(nop<=0):
    print("{} is Invalid Input".format(nop))
else:
    d={}
    for i in range(1,nop+1):
        print("-"*50)
        print("Enter {} Pair of Values".format(i))
        key=input("\tEnter Key:")
        value = input("\tEnter Value:")
        d[key]=value # Adding the (Key,Value) to dict object
        print("-" * 50)
    else:
        print("Dict of Values")
        for k,v in d.items():
            print("\t{}--->{}".format(k,v))


