def long(st):
    str=[i.lower() for i in st]
    min=float('inf')# Oka positive infinity value ni assign chesam
    for s in str:
        if len(s)<min:
            min=len(s)
    i=0
    while i<min:
        for s in str:
            if s[i]!=str[0][i]:#Ikkada em avtundi antey s[i] ante s ki already oka string came so andulo frts character ni checking
                               #appudu str[0][i] ante str lo unna frst index lo unnavlue lo of character nxn laga checking
                return s[:i]#ikkada enti antey ekkadi carku i veltuntey paina condirion satisfy cheyyakund akkada varuku print chei ani ar
        i+=1
    return str[:i]
sr=["flower","flow","Flight"]
print(long(sr))