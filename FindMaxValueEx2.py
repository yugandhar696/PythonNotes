#Program for Finding Max Value from List of Values
#FindMaxValueEx1.py
nov=int(input("Enter How Many Values u want to enter:"))
if(nov<=0):
    print("{} is Invalid Input".format(nov))
else:
    lst=[] # for adding List of Values
    for i in range(1,nov+1):
        val=float(input("Enter {} Value:".format(i)))
        lst.append(val)
    else:
        #Code for Getting Max Value
        maxval=lst[0]
        for index in range(1,len(lst)):
            if(lst[index]>maxval):
                maxval=lst[index]
        else:
            print("Max Value({})={}".format(lst,maxval))
