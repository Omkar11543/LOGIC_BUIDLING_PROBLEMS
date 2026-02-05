txt="Hello Good Morning Guyz"
if "Good" in txt:
    print("'Good' is present in the string")
    
def slic(x):
    print(x[:7])#Slicing amtey manam ichina m to n range nundi print avtadi n lo unnadhi print avvadh
slic("Hello World")

#Strip() is an inbuilt function used to remove spaces at begining and ending of an string

def stripping(x):      
    print(x.strip())
stripping(" Hllo   Worled   ") # output: (Hllo   Worled)

#Used to change from lower case to upper case
def Upper(s):
    return s.upper()
print(Upper("svaEETh"))

#Used to change from upper case to lower case
def Lower(s):
    return s.lower()
x="ASTHALA VISTHA"
print(Lower(x))

#Used for replace the charcaters of an given string
def replacing(s):
    return s.replace("h","j")
s=print(replacing("hello"))

def spliting(s):#"split use endhuku antey manam split use chesi ekkada nundi word seperate avvalo cheptham"
    return s.split("j")
print(spliting("Jakkjanna"))

"""String Concatenation"""
def combine(a,b):
    return a+b#Strings ni combine cheseki use avtadi
print(combine("Hello","World"))

#Space ichi combine chedham
def combine(a,b):
    return a+" "+b
print(combine("Hello","World"))

"""String ni formats antey number ni string combine cheyyadam annamata"""

def f_number(s,age):#Ikkada f vachesi format number ante numb and strinf kalipeki
    return f"My thatha age is {age} and my thatha name is {s}"
print(f_number("Thatha vastade",67))

#ippudu Operations with using tht f 
def op(a,b):
    return f"A and B is ={a*b}"#Callinf fun kabatti return kedhnarey oka var lo f tho use combine chesi appudu ah var ni print cheyyali
print(op(4,5))

#Postional Format ante manakai nachina chota dhanini { } madyalo petti chestey chal
#Example
def op(price):
    return f"It cost {price} Dollars"
print(op(45))

# Ippudu enti antey like type casting kuda cheyyochu antey manam int to flot chestam ga alaga
#Without caling fun tho chedham
price=23
txt=f"The cost will be {price:.2f}"
print(txt)

str="this is called"
print(str.find("s"))# Ah word undho ledho chustadi
print(str.count("this"))#Ichina word enni sarlu repeat ayyindho telustadi
print(str.center(20,"$"))# MAnam ichina character use chesi vati madyalo ah string ni print chestadi
print(str.capitalize())#Frst ltter will become captial

"""Ee transalte ki manam frst Ok mapping cheskovali ante Dhiniki idhi ani cheppukoni oka var lo store cheyyali
   Chesaka adhi ela antey "var=maketrans("replace cheyalsindi","Em replace cheyyali ani cheppali)" aney function use chesi
   Appudu print lo translate() aney function use chestam like ela antey str.translate(var) 
   
   OR manam dictionary use chesi cheyyochu"""
txt=str.maketrans("t","D")
print(str.translate(txt))

txt = "Good night Sam!"

x = "mSa"
y = "eJo"
z = "odnght"

mytable = str.maketrans(x, y, z)

print(txt.translate(mytable))
