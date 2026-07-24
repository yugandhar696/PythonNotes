#SimpleInfStmtEx7.py
n=int(input("Enter Value of n:"))
if(n%2!=0):
    print("Weired")
if n%2==0 and n>=2 and n<=5:
    print("not weired")
if n%2==0 and 6<=n<=20:
    print("Weired")
if n%2==0 and n>20:
    print("not weired")