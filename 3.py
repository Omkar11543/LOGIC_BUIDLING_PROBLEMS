def count(s):
    s1=s.strip()
    n=len(s1)
    c=0
    for i in range(n-1 ,-1,-1):
        if s1[i]!=' ':
          c=c+1
        else:
            return c
    return c
print(count("a ab ccde "))
        
        
        
        
    