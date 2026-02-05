'''
List is collection of diff data types in an single var
mutable means changable
Syntax:[]
Allow Duplicates
Allow indices
Idhi indexes 0 to n and n to -n varku untadi
'''
list=[1,2]
p=type(list) 
print(p)
print(len(list))
'''
Methods in LIST
append():- Value ni last lo add chestadi 
extend():- Oka bunch of value ni last lo add chestadi NOTE:-Oka square Bracket lo ivvali
pop():-Oka element ni index base cheskoni remove chestadi
count():- Oka element list lo enni sarlu repeat ayyindi anedi cheptadi
remove():-Oka ichina element ni remove chestadi
List ni slice cheyyali antey [start:stop:skip] 
                             [Ekkada strating:ekkada stoppping:Enni skip cheyyali]
'''
list.append("value")
print(list)
list.extend(["Saveetha","Waste","Collage"])
print(list)
list.pop(1)
print(list)
print(list.count("value"))
list.remove("Collage")
print(list)
list1=[1,2]
print(len(list1))