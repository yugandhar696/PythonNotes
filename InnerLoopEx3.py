#Program for Demonstrating the Need of Inner Loops
#InnerLoopEx3.py
i=1
while(i<=5): # Outer Loop
    print("="*50)
    print("Outer Loop: Value of i=",i)
    print("=" * 50)
    for j in range(3,0,-1): # Inner Loop
        print("\tInner Loop: Value of j=",j)
    else:
        print("-------------------------------")
        print("\tCame Out-off Inner Loop")
        i=i+1
else:
    print("=" * 50)
    print("Came Out-off outer Loop")
