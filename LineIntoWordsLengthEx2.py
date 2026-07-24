#Proigram for accepting a Line of Text and
# display them in the form of words with length and place them Dict
#LineIntoWordsLengthEx2.py
line=input("Enter a Line of Text:")
print("Given Line={}".format(line))
words=line.split() # words=['Dear', 'Student', 'Read', 'Python', 'Notes']
print("Given Line into words")
d={} # Creating an Empty Dict
for word in words:
    d[word]=len(word)
else:
    for w,wl in d.items():
        print("\t{}--->{}".format(w,wl))

