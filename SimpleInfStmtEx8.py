#SimpleInfStmtEx8.py
n=int(input("Enter Value of n:"))
if(n%2!=0):
    print("Weired")
if n%2==0 and  n in range(2,6):
    print("not weired")
if n%2==0 and n in range(6,21):
    print("Weired")
if n%2==0 and n>20:
    print("not weired")