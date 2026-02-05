def maj(arr):
    freq={}
    temp,F=0,None
    for i in arr:
        freq[i]=freq.get(i,0)+1
    for i in freq:
        if temp<freq[i]:
            temp=freq[i]
            F=i
    return F
arr=[2,3,22,4,22,22,3,1]
print(maj(arr))
            