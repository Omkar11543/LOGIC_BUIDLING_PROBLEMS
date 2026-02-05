arr=["hello","bae","hello","bae","hello"]
freq={}
max,empty=0,None
for i in arr:
    freq[i]=freq.get(i,0)+1
for i in freq:
    if freq[i]>max:
        max=freq[i]
        empty=i
print(max,empty)