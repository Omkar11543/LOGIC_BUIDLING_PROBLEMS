def nam2():#Creating a function
    print("Second type")
nam2()#Callling a Function


def nam3(keys):#Creating a function with parameter
    print(keys)
nam3(3)#calling fun


def nam4(*keys):# '*' anedhi nv just no of values ni direct ga pass chestuntey use cheyyali appudu kuda neeku enni arguemnts unnayo teliyanappud
    print(keys[2])#Arbitary arguments
nam4("s","s1","s3")


def nam5(**keys):#** used when no of arguments are unknown ((** anedhi eppudu aytey key ki value ichinappudu appudu used ))
    print("Hii"+keys["cild"])# we should use tht parameter name and a argument name within a square bracket
nam5(child="blind",cild="Blind",hug="<Hugdiya")#We should use like this  Arbitary key arguments


def nam6(child,child1,child3):#Idhi oka type of method annamata equal value ante arguments unnapudu"
    print(child3)
nam6("omkar","ganesh","Jathiratnalu")


def nam7(chid="nowrway"): # E function llo unna speciality enti antey manam kindha call xheskoni values anevi i means arguemnts pass chesam
    print(chid)  # But ikkada aytey Ekkada aytey pass chetyyalodho akkada default ga tiseskuntadi
nam7("Finland")
nam7("England")
nam7("NewzLand")
nam7()

def nam8(x):
    print(x)
nam8(0)