#Proghram for accepting a Digit and Display Its Name
#DigitEx1.py
dictobj={0:"ZERO",1:"ONE",2:"TWO",3:"THREE",4:"FOUR",5:"FIVE",6:"SIX",7:"SEVEN",8:"EIGHT",9:"NINE"}
dig=int(input("Enter any Digit:")) # d= 0 1 2 3 4 5 6 7 8 9
res=dictobj.get(dig) if dictobj.get(dig)!=None else "+VE NUMBER" if dig>0 \
    else "-VE DIGIT" if dig<0 and dig in [-1,-2,-3,-4,-5,-6,-7,-8,-9] else "-VE NUMBER"
print("{} is {}".format(dig,res))

