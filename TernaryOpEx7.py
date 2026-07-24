#Program for accepting a Word and Find Wehther It is Vowel OR Not
#TernaryOpEx7.py
word=input("Enter Any Word/Line:")#  Python OR sky
res="Vowel Word" if ('a' in word or 'e' in word or 'i' in word
                     or 'o' in word or 'u' in word) else "Not Vowel Word"
print("{} is {}".format(word,res))
