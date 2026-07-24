#program for accepting a Line of Text and Get Vowels and Consonants
#ContinueStmtEx8.py
line=input("Enter a Line of Text:") # Python is an oop lang
vs=[]
for ch in line:
    if ch.lower() in ['a','e','i','o','u']:
        vs.append(ch)
else:
    cs=[]
    for ch in line: # Python is an oop lang
        if ch.isalpha() and ch.lower() not in list("aeiou"):
            cs.append(ch)
    else:
        print("Given Line=",line)
        print("Vowels List={} Number of Vowels={}".format(vs,len(vs)))
        print("Cons List={} Number of Cons={}".format(cs, len(cs)))




