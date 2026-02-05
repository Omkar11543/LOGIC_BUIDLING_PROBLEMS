def mini(n):
    frq={}
    m=float('inf')
    ele=None
    for i in n:
        frq[i]=frq.get(i,0)+1
    for i in frq:
        if frq[i]<m:
            m=frq[i]
            ele=i
    return ele
n=[1,1,2,3,4,4,4]
print(mini(n))
    