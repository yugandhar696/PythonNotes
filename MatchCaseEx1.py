#program for Implmenting all Arithmetic Operations by using Match Case
#MatchCaseEx1.py
import sys
print("="*60)
print("\t\tArithmetic Operations")
print("="*60)
print("\t\t1. Addition")
print("\t\t2. Substraction")
print("\t\t3. Multiplication")
print("\t\t4. Division")
print("\t\t5. FloorDivsion")
print("\t\t6. Modulo Division")
print("\t\t7. Exponentiation")
print("\t\t8. Exit")
print("="*60)
ch=int(input("Enter UR Choice:"))
match(ch):
    case 1:
        a=float(input("Enter First Value for addition:"))
        b=float(input("Enter Second Value for addition:"))
        print("\t\tSum({},{})={}".format(a,b,a+b))
    case 2:
        print("Enter two Values for Substraction")
        a,b=float(input()),float(input())
        print("\t\tSub({},{})={}".format(a, b, a - b))
    case 3:
        print("Enter two Values for Multiplication")
        a, b = float(input()), float(input())
        print("\t\tMul({},{})={}".format(a, b, a * b))
    case 4:
        a = float(input("Enter First Value for Normal Div:"))
        b = float(input("Enter Second Value for Normal Div:"))
        print("\t\tDiv({},{})={}".format(a, b, a / b))
    case 5:
        a = float(input("Enter First Value for Floor Div:"))
        b = float(input("Enter Second Value for Florr Div:"))
        print("\t\tFloor Div({},{})={}".format(a, b, a // b))
    case 6:
        a = float(input("Enter First Value for Mod Div:"))
        b = float(input("Enter Second Value for Mod Div:"))
        print("\t\tMOdDiv({},{})={}".format(a, b, a % b))
    case 7:
        a = float(input("Enter Base:"))
        b = float(input("Enter Power:"))
        print("\t\tPow({},{})={}".format(a, b, a ** b))
    case 8:
        print("Thx for Using Program")
        sys.exit()
    case _:
        print("Ur Selection of Operation is Wrong--try again")
print("Match Case Program Completed")

