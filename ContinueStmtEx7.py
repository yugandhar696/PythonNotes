#Program for accepting List of words and get Only Palindorm Values
#ContinueStmtEx7.py
nov=int(input("Enter How Many wORDS u have:"))
if(nov<=0):
    print("{} is Invalid Input".format(nov))
else:
    lst=[] # empty List
    for i in range(1,nov+1):
        val=input("Enter {} wORD:".format(i))
        lst.append(val)
    else:
        print("List of Words=",lst)
        #Code for getting Palindrome words
        plist=[]
        for val in lst:
            if(val.lower()!=val[::-1].lower()):
                continue
            plist.append(val)
        else:
            print("List of Palindrome Words=",plist)
