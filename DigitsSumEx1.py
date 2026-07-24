#Program for Finding Sum of Digits of Given Number
#DigitsSumEx1.py
n=int(input("Enter any Number:"))
if(n<=0):
    print("{} Invaid Input".format(n))
else:
    s=0
    for dig in str(n):
        s+=int(dig)
    else:
        print("sum_of_digits({})={}".format(n,s))


