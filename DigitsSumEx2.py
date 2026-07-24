#Program for Finding Sum of Digits of Given Number
#DigitsSumEx1.py
n=int(input("Enter any Number:")) # n=4589
if(n<=0):
    print("{} Invaid Input".format(n))
else:
    s=0
    tn=n
    while(n>0):
        dig=n%10
        s=s+dig
        n=n//10
    else:
        print("sum_of_digits({})={}".format(tn, s))


