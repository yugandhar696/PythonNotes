#Program for Reading the Key,value for dict and display those Values
#ReadDictValuesEx2.py
nop=int(input("Enter How Many Pairs of Values u have:"))
if(nop<=0):
    print("{} is Invalid Input".format(nop))
else:
    d={}
    for i in range(1,nop+1):
        print("-"*50)
        print("Enter {} Pair of Values".format(i))
        key=input("\tEnter Ur Name(Key):")
        marks=[]
        for m in input("\tEnter 3 Subject Marks Separated by Space:").split():
            marks.append(int(m))

        d[key]=marks # Adding the (Key,Value) to dict object
        print("-" * 50)
    else:
        print("------------------------------------")
        print("Given Dict of Values")
        print("------------------------------------")
        for k,v in d.items():
            print("\t{}--->{}".format(k,v))
        print("------------------------------------")
        #Accept the name of student to find average marks
        name=input("Enter the Name of the student:")
        if(d.get(name)!=None):
            print("Ur name:{}".format(name))
            marks=d.get(name)
            sm=0
            for m in marks:
                sm=sm+m
            print("Sum of Marks=",sm)
            print("Average Marks=",(sm/len(marks)))
        else:
            print("Ur name:{} Invalid".format(name))
        print("------------------------------------")




