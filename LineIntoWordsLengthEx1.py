#Proigram for accepting a Line of Text and
# display them in the form of words with length and place them Dict
#LineIntoWordsLengthEx1.py
line=input("Enter a Line of Text:")
print("Given Line={}".format(line))
words=line.split() # words=['Dear', 'Student', 'Read', 'Python', 'Notes']
print("Given Line into words")
for word in words:
    print("\t{}--->{}".format(word,len(word)))

