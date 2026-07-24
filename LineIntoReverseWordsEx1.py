#Program for accepting a Line of Text and display Word Reverse
#LineIntoReverseWordsEx1.py
line=input("Enter a Line of Text:")
print("Given Line\n{}".format(line))
words=line.split() # words=['Dear', 'Student', 'Read', 'Python', 'Notes']
for index in range(len(words)):
    words[index]=words[index][::-1]
print(" ".join(words))