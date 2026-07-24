#Program for Finding Sum of Digits of Given Number
#DigitsSumEx1.py
n=int(input("Enter any Number:"))
if(n<=0):
    print("{} Invaid Input".format(n))
else:
    lst=[]
    for val in list(str(n)):
        lst.append(int(val))
    else:
        print("sum_of_digits({})={}".format(n,sum(lst)))



