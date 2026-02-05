def anag(s1,s2):
    a=s1.lower()
    b=s2.lower()
    a1=list(a)
    b2=list(b)
    c=0
    if(len(s1)!=len(s2)):
        return False
    else:
        for i in range(0,len(a)):
            for j in range(0,len(b)):
                if(a1[i]==b2[j]):
                    c=c+1
    if(c>1):
        return True
    else:
        return False
            
s1="Omkar"
s2="Rakmop"
print(anag(s1,s2))
            