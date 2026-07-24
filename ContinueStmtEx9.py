#program for accepting a Line of Text and Get Vowels and Consonants
#ContinueStmtEx9.py
line=input("Enter a Line of Text:") # Python is an oop lang
vs=[]
cs=[]
for ch in line:
    if ch.lower() in ['a','e','i','o','u']:
        vs.append(ch)
    elif ch.isalpha() and ch.lower() not in list("aeiou"):
            cs.append(ch)
else:
    print("Given Line=",line)
    print("Vowels List={} Number of Vowels={}".format(vs,len(vs)))
    print("Cons List={} Number of Cons={}".format(cs, len(cs)))




