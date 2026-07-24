#Program for accepting List of Values and get Only +Ve Values
#ContinueStmtEx5.py
nov=int(input("Enter How Many Values u have:"))
if(nov<=0):
    print("{} is Invalid Input".format(nov))
else:
    lst=[] # empty List
    for i in range(1,nov+1):
        val=float(input("Enter {} Value:".format(i)))
        lst.append(val)
    else:
        print("List of Values=",lst)# [10.0, -12.0, 20.0, -34.0, -56.0, 0.0]
        #Code for getting +Ve Values
        pslist=[] # for adding +Ve values
        for val in lst:
            if(val<=0):
                continue
            pslist.append(val)
        else:
            print("List of +VE Values=",pslist)


